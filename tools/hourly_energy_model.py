#!/usr/bin/env python3
"""Run a transparent hourly clean-energy and battery screening simulation.

CSV input columns (one row per consecutive hour):
timestamp,facility_load_mw,onsite_renewable_mw,contracted_renewable_mw,firm_clean_mw

The model charges storage only from clean-energy surplus. It is a planning screen,
not a grid study, protection design, dispatch guarantee, or engineering approval.
"""
import argparse
import csv
import json
import math
from datetime import datetime, timedelta, timezone
from pathlib import Path

REQUIRED_COLUMNS = (
    "timestamp",
    "facility_load_mw",
    "onsite_renewable_mw",
    "contracted_renewable_mw",
    "firm_clean_mw",
)


def finite_number(value, name):
    try:
        result = float(value)
    except (TypeError, ValueError):
        raise ValueError(f"{name} must be a number") from None
    if not math.isfinite(result) or result < 0:
        raise ValueError(f"{name} must be finite and non-negative")
    return result


def config_number(config, key, default):
    return finite_number(config.get(key, default), key)


def config_fraction(config, key, default):
    value = config_number(config, key, default)
    if value > 1:
        raise ValueError(f"{key} must be between 0 and 1")
    return value


def read_hourly_csv(path):
    rows = []
    previous = None
    previous_tz = None
    with Path(path).open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        missing = [column for column in REQUIRED_COLUMNS if column not in (reader.fieldnames or [])]
        if missing:
            raise ValueError("CSV is missing required columns: " + ", ".join(missing))
        for line_number, raw in enumerate(reader, start=2):
            try:
                timestamp = datetime.fromisoformat(raw["timestamp"].strip().replace("Z", "+00:00"))
            except (TypeError, ValueError):
                raise ValueError(f"Invalid ISO timestamp on CSV line {line_number}") from None
            tz_aware = timestamp.tzinfo is not None
            if previous is not None:
                if tz_aware != previous_tz:
                    raise ValueError("Timestamps must consistently include or omit a timezone")
                if timestamp - previous != timedelta(hours=1):
                    raise ValueError(
                        f"Timestamps must be consecutive hourly records; problem on line {line_number}"
                    )
            previous = timestamp
            previous_tz = tz_aware
            row = {"timestamp": timestamp.isoformat()}
            for column in REQUIRED_COLUMNS[1:]:
                row[column] = finite_number(raw[column], f"{column} on line {line_number}")
            rows.append(row)
    if not rows:
        raise ValueError("CSV contains no hourly data rows")
    return rows


def simulate(rows, config):
    if not isinstance(config, dict):
        raise ValueError("Battery configuration must be a JSON object")
    if not rows:
        raise ValueError("At least one hourly row is required")

    capacity = config_number(config, "battery_capacity_mwh", 0)
    discharge_mw = config_number(config, "battery_power_mw", 0)
    charge_mw = config_number(config, "battery_charge_power_mw", discharge_mw)
    reserve = config_fraction(config, "battery_reserve_fraction", 0.10)
    initial_soc = config_fraction(config, "initial_soc_fraction", reserve)
    round_trip = config_fraction(config, "round_trip_efficiency", 0.90)
    grid_limit = config_number(config, "grid_import_limit_mw", 1_000_000_000)
    if round_trip <= 0:
        raise ValueError("round_trip_efficiency must be greater than zero")
    if initial_soc < reserve:
        raise ValueError("initial_soc_fraction cannot be below battery_reserve_fraction")
    if capacity == 0 and (discharge_mw > 0 or charge_mw > 0):
        raise ValueError("Battery power cannot be configured when battery capacity is zero")

    # Split round-trip efficiency evenly between charging and discharging.
    charge_eff = math.sqrt(round_trip)
    discharge_eff = math.sqrt(round_trip)
    minimum_energy = capacity * reserve
    stored_energy = capacity * initial_soc
    initial_energy = stored_energy

    totals = {
        "facility_load_mwh": 0.0,
        "direct_clean_to_load_mwh": 0.0,
        "battery_clean_to_load_mwh": 0.0,
        "grid_import_mwh": 0.0,
        "unserved_load_mwh": 0.0,
        "clean_energy_curtailed_mwh": 0.0,
        "battery_charge_input_mwh": 0.0,
        "battery_discharge_output_mwh": 0.0,
    }
    peak_grid_import = 0.0
    peak_battery_charge = 0.0
    peak_battery_discharge = 0.0
    hourly_results = []

    for row in rows:
        load = row["facility_load_mw"]
        clean_available = (
            row["onsite_renewable_mw"]
            + row["contracted_renewable_mw"]
            + row["firm_clean_mw"]
        )
        direct_clean = min(load, clean_available)
        surplus = max(0.0, clean_available - load)
        deficit = max(0.0, load - clean_available)

        charge_input = min(
            surplus,
            charge_mw,
            max(0.0, (capacity - stored_energy) / charge_eff),
        )
        stored_energy += charge_input * charge_eff
        curtailed = surplus - charge_input

        discharge_output = min(
            deficit,
            discharge_mw,
            max(0.0, (stored_energy - minimum_energy) * discharge_eff),
        )
        stored_energy -= discharge_output / discharge_eff
        remaining_deficit = deficit - discharge_output
        grid_import = min(remaining_deficit, grid_limit)
        unserved = remaining_deficit - grid_import

        totals["facility_load_mwh"] += load
        totals["direct_clean_to_load_mwh"] += direct_clean
        totals["battery_clean_to_load_mwh"] += discharge_output
        totals["grid_import_mwh"] += grid_import
        totals["unserved_load_mwh"] += unserved
        totals["clean_energy_curtailed_mwh"] += curtailed
        totals["battery_charge_input_mwh"] += charge_input
        totals["battery_discharge_output_mwh"] += discharge_output
        peak_grid_import = max(peak_grid_import, grid_import)
        peak_battery_charge = max(peak_battery_charge, charge_input)
        peak_battery_discharge = max(peak_battery_discharge, discharge_output)

        hourly_results.append({
            "timestamp": row["timestamp"],
            "load_mw": round(load, 6),
            "clean_available_mw": round(clean_available, 6),
            "direct_clean_to_load_mw": round(direct_clean, 6),
            "battery_charge_input_mw": round(charge_input, 6),
            "battery_discharge_to_load_mw": round(discharge_output, 6),
            "grid_import_mw": round(grid_import, 6),
            "unserved_load_mw": round(unserved, 6),
            "battery_soc_mwh_end": round(stored_energy, 6),
            "clean_energy_curtailed_mw": round(curtailed, 6),
        })

    load_total = totals["facility_load_mwh"]
    clean_delivered = (
        totals["direct_clean_to_load_mwh"] + totals["battery_clean_to_load_mwh"]
    )
    battery_losses = (
        totals["battery_charge_input_mwh"]
        - totals["battery_discharge_output_mwh"]
        + initial_energy
        - stored_energy
    )
    # The expression above is energy balance across the battery, including net SOC change.
    summary = {
        "hours_modelled": len(rows),
        "complete_non_leap_year": len(rows) == 8760,
        "complete_leap_year": len(rows) == 8784,
        "facility_load_mwh": round(load_total, 3),
        "clean_energy_delivered_to_load_mwh": round(clean_delivered, 3),
        "direct_clean_energy_to_load_mwh": round(totals["direct_clean_to_load_mwh"], 3),
        "battery_energy_delivered_to_load_mwh": round(totals["battery_clean_to_load_mwh"], 3),
        "grid_import_mwh": round(totals["grid_import_mwh"], 3),
        "unserved_load_mwh": round(totals["unserved_load_mwh"], 3),
        "clean_energy_curtailed_mwh": round(totals["clean_energy_curtailed_mwh"], 3),
        "battery_charge_input_mwh": round(totals["battery_charge_input_mwh"], 3),
        "battery_discharge_output_mwh": round(totals["battery_discharge_output_mwh"], 3),
        "battery_conversion_and_net_storage_change_mwh": round(battery_losses, 3),
        "battery_soc_start_mwh": round(initial_energy, 3),
        "battery_soc_end_mwh": round(stored_energy, 3),
        "clean_energy_share_of_load_percent": (
            round(100 * clean_delivered / load_total, 3) if load_total else 0.0
        ),
        "grid_import_share_of_load_percent": (
            round(100 * totals["grid_import_mwh"] / load_total, 3) if load_total else 0.0
        ),
        "peak_grid_import_mw": round(peak_grid_import, 3),
        "peak_battery_charge_mw": round(peak_battery_charge, 3),
        "peak_battery_discharge_mw": round(peak_battery_discharge, 3),
        "warnings": [
            "This result covers only the timestamps supplied; short samples are not annual forecasts.",
            "Contracted and firm clean supply are treated as available in the exact hours entered.",
            "Battery charging is restricted to hourly clean-energy surplus; grid charging is not modelled.",
            "Initial battery energy above the reserve is treated as clean-origin energy.",
            "Hourly average MW inputs do not capture sub-hourly peaks, transients, or power quality.",
            "No grid, generator, UPS, protection, islanding, degradation, weather, or price optimization is validated.",
            "Use a full year of verified interval data and site-specific generation profiles before drawing annual conclusions.",
        ],
    }
    return {"summary": summary, "hourly": hourly_results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("hourly_csv", type=Path, help="Consecutive hourly facility and clean-supply data")
    parser.add_argument("config_json", type=Path, help="Battery and grid screening settings")
    parser.add_argument("--output", type=Path, help="Write full summary and hourly results as JSON")
    args = parser.parse_args()
    try:
        rows = read_hourly_csv(args.hourly_csv)
        config = json.loads(args.config_json.read_text(encoding="utf-8"))
        result = simulate(rows, config)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        parser.error(str(exc))
    rendered = json.dumps(result, indent=2)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(json.dumps(result["summary"], indent=2))


if __name__ == "__main__":
    main()
