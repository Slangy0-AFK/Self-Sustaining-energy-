#!/usr/bin/env python3
"""Screen annual clean-energy balance and simplified battery autonomy from JSON.

Not an hourly dispatch model, engineering design, or performance guarantee.
Uses only the Python standard library.
"""
import argparse
import json
import math
from pathlib import Path

HOURS_PER_YEAR = 8760.0


def number(data, key, default=0.0):
    value = data.get(key, default)
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{key} must be a number")
    value = float(value)
    if not math.isfinite(value):
        raise ValueError(f"{key} must be finite")
    if value < 0:
        raise ValueError(f"{key} cannot be negative")
    return value


def fraction(data, key, default):
    value = number(data, key, default)
    if value > 1:
        raise ValueError(f"{key} must be between 0 and 1")
    return value


def calculate(data):
    if not isinstance(data, dict):
        raise ValueError("Input data must be a JSON object")

    load = number(data, "average_facility_load_mw")
    if load <= 0:
        raise ValueError("average_facility_load_mw must be greater than zero")
    critical_share = fraction(data, "critical_load_fraction", 1.0)
    if critical_share <= 0:
        raise ValueError("critical_load_fraction must be greater than zero")

    solar_mw = number(data, "onsite_solar_dc_mw")
    solar_yield = number(data, "solar_specific_yield_kwh_per_kw_year")
    contracted = number(data, "contracted_renewable_mwh_per_year")
    firm_clean = number(data, "firm_clean_energy_mwh_per_year")
    annual_load = load * HOURS_PER_YEAR
    solar_mwh = solar_mw * solar_yield
    renewable = solar_mwh + contracted
    clean = renewable + firm_clean

    battery_mwh = number(data, "battery_nameplate_mwh")
    battery_mw = number(data, "battery_power_mw")
    usable = fraction(data, "battery_usable_fraction", 0.90)
    reserve = fraction(data, "battery_reserve_fraction", 0.10)
    efficiency = fraction(data, "battery_discharge_efficiency", 0.95)
    if usable <= 0 or reserve >= 1 or efficiency <= 0:
        raise ValueError(
            "Battery usable fraction and efficiency must be >0; reserve must be <1"
        )
    deliverable = battery_mwh * usable * (1 - reserve) * efficiency
    critical_mw = load * critical_share

    return {
        "facility": data.get("facility_name", "Unnamed facility"),
        "annual_facility_energy_mwh": round(annual_load, 2),
        "onsite_solar_energy_mwh_per_year": round(solar_mwh, 2),
        "contracted_renewable_mwh_per_year": round(contracted, 2),
        "firm_clean_energy_mwh_per_year": round(firm_clean, 2),
        "renewable_annual_coverage_percent": round(100 * renewable / annual_load, 2),
        "clean_energy_annual_coverage_percent": round(100 * clean / annual_load, 2),
        "annual_clean_energy_shortfall_mwh": round(max(0, annual_load - clean), 2),
        "annual_clean_energy_surplus_mwh": round(max(0, clean - annual_load), 2),
        "critical_load_mw_assumed": round(critical_mw, 3),
        "battery_deliverable_energy_after_reserve_mwh": round(deliverable, 2),
        "estimated_battery_autonomy_hours": round(deliverable / critical_mw, 2),
        "battery_power_covers_assumed_critical_load": (
            battery_mw >= critical_mw and battery_mw > 0
        ),
        "warnings": [
            "Annual energy coverage does not prove 24/7 clean-energy matching.",
            "Battery autonomy is a simplified estimate, not a guaranteed runtime.",
            "Check battery MW against peak, transient, UPS, and motor-start requirements.",
            "No grid, generator, UPS, protection, or islanding design is validated.",
            "Replace example inputs with measured site data and verified resource data.",
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_json", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input_json.read_text(encoding="utf-8"))
        result = calculate(data)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        parser.error(str(exc))
    rendered = json.dumps(result, indent=2)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
