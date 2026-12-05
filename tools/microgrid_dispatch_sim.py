#!/usr/bin/env python3
"""Hourly solar + battery + firm-generator dispatch screening model.

PV serves load first; surplus charges the battery; deficits discharge it;
the generator supplies the remaining deficit; unused PV is curtailed.

This is a screening model, not an electrical design or operating controller.
"""
import argparse
import math
import sys

import numpy as np


def _finite_nonnegative(value, name):
    value = float(value)
    if not math.isfinite(value) or value < 0:
        raise ValueError(f"{name} must be finite and non-negative")
    return value


def synthetic_year(seed=0, lat=42.0, kmean=0.50, kamp=0.12, specific_yield=1400.0):
    """Synthetic hourly PV output in kW per kWdc, scaled to annual specific yield."""
    if not -90 <= lat <= 90:
        raise ValueError("latitude must be between -90 and 90 degrees")
    if specific_yield <= 0 or not math.isfinite(specific_yield):
        raise ValueError("specific yield must be finite and greater than zero")
    rng = np.random.default_rng(seed)
    d = np.arange(365)
    mean = kmean + kamp * np.sin(2 * np.pi * (d - 80) / 365)
    k = np.zeros(365)
    x = 0.0
    for i in range(365):
        x = 0.55 * x + rng.normal(0, 0.20)
        k[i] = min(max(mean[i] + x * 0.8, 0.08), 0.95)
    phi = math.radians(lat)
    ghi = np.zeros((365, 24))
    for i in range(365):
        dec = math.radians(23.45 * math.sin(2 * math.pi * (284 + i + 1) / 365))
        for h in range(24):
            w = math.radians(15 * (h + 0.5 - 12))
            cz = math.sin(phi) * math.sin(dec) + math.cos(phi) * math.cos(dec) * math.cos(w)
            if cz > 0.02:
                cs = 1098 * cz * math.exp(-0.059 / cz)
                ghi[i, h] = cs * k[i] * (1 + rng.normal(0, 0.05))
    ghi = np.clip(ghi, 0, None).ravel() / 1000.0
    return ghi * (specific_yield / ghi.sum())


def dispatch(pv_per_kwdc, pv_kwdc, load_kw, bess_kwh, dod=0.9, eol=0.8,
             rte=0.88, crate_h=2.0, soc0=0.0, generator_kw=None):
    """Dispatch one hourly year. Initial SOC defaults to zero to avoid free energy."""
    pv_kwdc = _finite_nonnegative(pv_kwdc, "PV capacity")
    bess_kwh = _finite_nonnegative(bess_kwh, "battery capacity")
    if crate_h <= 0 or not math.isfinite(crate_h):
        raise ValueError("battery duration must be finite and greater than zero")
    for value, name in ((dod, "depth of discharge"), (eol, "end-of-life capacity"),
                        (rte, "round-trip efficiency"), (soc0, "initial SOC")):
        if not math.isfinite(value) or not 0 <= value <= 1:
            raise ValueError(f"{name} must be between 0 and 1")
    if rte <= 0:
        raise ValueError("round-trip efficiency must be greater than zero")
    pv_profile = np.asarray(pv_per_kwdc, dtype=float)
    load = np.full(len(pv_profile), float(load_kw)) if np.isscalar(load_kw) else np.asarray(load_kw, dtype=float)
    if pv_profile.ndim != 1 or load.ndim != 1 or len(load) != len(pv_profile) or len(load) == 0:
        raise ValueError("PV and load profiles must be non-empty one-dimensional arrays of equal length")
    if not np.all(np.isfinite(pv_profile)) or np.any(pv_profile < 0):
        raise ValueError("PV profile must contain only finite non-negative values")
    if not np.all(np.isfinite(load)) or np.any(load < 0):
        raise ValueError("load profile must contain only finite non-negative values")
    if soc0 > 0 and bess_kwh == 0:
        raise ValueError("initial SOC must be zero when battery capacity is zero")

    if generator_kw is not None:
        generator_kw = _finite_nonnegative(generator_kw, "generator capacity")
    generator_limit = math.inf if generator_kw is None else generator_kw

    pv = pv_profile * pv_kwdc
    usable = bess_kwh * dod * eol
    power = bess_kwh / crate_h if bess_kwh > 0 else 0.0
    eta = math.sqrt(rte)
    soc = soc0 * usable
    gen = np.zeros(len(pv)); dis = np.zeros(len(pv)); direct = np.zeros(len(pv))
    cur = np.zeros(len(pv)); soc_hist = np.zeros(len(pv)); unserved = np.zeros(len(pv))
    for i in range(len(pv)):
        p, l = pv[i], load[i]
        direct[i] = min(p, l)
        surplus = max(p - l, 0.0)
        deficit = max(l - p, 0.0)
        ch = min(surplus, power, max(usable - soc, 0.0) / eta)
        di = min(deficit, power, soc * eta)
        soc = soc + ch * eta - di / eta
        remaining = deficit - di
        gen[i] = min(remaining, generator_limit)
        unserved[i] = remaining - gen[i]
        dis[i] = di
        cur[i] = surplus - ch
        soc_hist[i] = soc
    return dict(pv=pv, load=load, direct=direct, dis=dis, gen=gen, unserved=unserved,
                cur=cur, soc=soc_hist)


def summarize(r, kwh_per_liter=3.8):
    kwh_per_liter = _finite_nonnegative(kwh_per_liter, "generator kWh per liter")
    if kwh_per_liter == 0:
        raise ValueError("generator kWh per liter must be greater than zero")
    gen = r["gen"]
    unserved = r.get("unserved", np.zeros_like(gen))
    if len(gen) < 336:
        raise ValueError("at least 336 hourly records are required for 14-day fuel windows")
    run = longest = 0
    for v in gen > 1:
        run = run + 1 if v else 0
        longest = max(longest, run)
    w7 = np.convolve(gen, np.ones(168), "valid").max() / 1000
    w14 = np.convolve(gen, np.ones(336), "valid").max() / 1000
    load_total = r["load"].sum()
    pv_total = r["pv"].sum()
    return {
        "renewable_pct": (r["direct"].sum() + r["dis"].sum()) / load_total * 100 if load_total else 0.0,
        "generator_gwh": gen.sum() / 1e6,
        "unserved_load_gwh": unserved.sum() / 1e6,
        "generator_peak_kw": float(gen.max()) if len(gen) else 0.0,
        "curtailed_pct_of_pv": r["cur"].sum() / max(pv_total, 1) * 100,
        "gen_hours": int((gen > 1).sum()),
        "longest_run_h": longest,
        "worst_7d_mwh": w7,
        "worst_14d_mwh": w14,
        "fuel_7d_liters": w7 * 1000 / kwh_per_liter,
        "fuel_14d_liters": w14 * 1000 / kwh_per_liter,
        "fuel_year_liters": gen.sum() / kwh_per_liter,
    }


def read_col(path, n=8760):
    vals = np.loadtxt(path, delimiter=",", ndmin=1)
    if vals.ndim > 1:
        vals = vals[:, -1]
    if len(vals) != n:
        sys.exit("%s must have %d rows, found %d" % (path, n, len(vals)))
    if not np.all(np.isfinite(vals)) or np.any(vals < 0):
        sys.exit("%s must contain only finite, non-negative numbers" % path)
    return vals


def main():
    ap = argparse.ArgumentParser(description="Solar + battery + generator dispatch sweep")
    ap.add_argument("--load-kw", type=float, required=True, help="average facility load, kW")
    ap.add_argument("--pv-mwdc", type=float, nargs="+", required=True)
    ap.add_argument("--bess-mwh", type=float, nargs="+", required=True, help="battery NAMEPLATE MWh")
    ap.add_argument("--pv-csv", help="8760 rows of kW per kWdc")
    ap.add_argument("--load-csv", help="8760 rows of load shape (1.0 = average)")
    ap.add_argument("--lat", type=float, default=42.0, help="synthetic weather latitude")
    ap.add_argument("--yield", dest="yld", type=float, default=1400.0, help="synthetic weather specific yield, kWh/kWdc/yr")
    ap.add_argument("--kmean", type=float, default=0.50, help="synthetic mean clearness (0.42 cloudy, 0.62 sunny)")
    ap.add_argument("--seeds", type=int, default=4, help="synthetic years to average")
    ap.add_argument("--dod", type=float, default=0.9)
    ap.add_argument("--eol", type=float, default=0.8)
    ap.add_argument("--rte", type=float, default=0.88)
    ap.add_argument("--crate-h", type=float, default=2.0, help="battery hours at full power")
    ap.add_argument("--initial-soc", type=float, default=0.0, help="initial SOC fraction; default 0 avoids free starting energy")
    ap.add_argument("--generator-kw", type=float, help="firm generator output limit in kW; omit for unlimited-generator screening")
    ap.add_argument("--kwh-per-liter", type=float, default=3.8, help="generator electricity per liter of fuel")
    ap.add_argument("--export", help="write hourly results for the FIRST pv/bess pair to this CSV")
    a = ap.parse_args()
    try:
        if a.load_kw < 0 or not math.isfinite(a.load_kw):
            raise ValueError("--load-kw must be finite and non-negative")
        if a.seeds < 1:
            raise ValueError("--seeds must be at least 1")
        if any(not math.isfinite(x) or x < 0 for x in a.pv_mwdc + a.bess_mwh):
            raise ValueError("PV and battery sizes must be finite and non-negative")
        if a.load_csv:
            shape = read_col(a.load_csv)
        else:
            shape = np.ones(8760)
        load = a.load_kw * shape
        if a.pv_csv:
            years = [read_col(a.pv_csv)]
            src = "your PV data"
        else:
            years = [synthetic_year(s, a.lat, a.kmean, 0.12, a.yld) for s in range(a.seeds)]
            src = "SYNTHETIC weather (lat %.0f, yield %.0f, %d years): scoping only" % (a.lat, a.yld, a.seeds)
        if not 0 <= a.initial_soc <= 1:
            raise ValueError("--initial-soc must be between 0 and 1")
        if a.generator_kw is not None and (a.generator_kw < 0 or not math.isfinite(a.generator_kw)):
            raise ValueError("--generator-kw must be finite and non-negative")
        if not 0 < a.kwh_per_liter or not math.isfinite(a.kwh_per_liter):
            raise ValueError("--kwh-per-liter must be finite and greater than zero")
    except ValueError as exc:
        ap.error(str(exc))

    print("Data:", src)
    print("Average load: %.0f kW  (%.2f GWh/yr)" % (load.mean(), load.sum() / 1e6))
    print("%8s %8s | %8s %8s %9s %9s %6s %7s %9s %9s %10s %10s %11s" % (
        "PV MWdc", "BESS MWh", "renew %", "gen GWh", "unserved", "gen peak", "gen h", "run h",
        "7d MWh", "14d MWh", "fuel7d L", "fuel14d L", "fuel-year L"))
    first = True
    for pv in a.pv_mwdc:
        for b in a.bess_mwh:
            rows = []
            for y in years:
                r = dispatch(y, pv * 1000, load, b * 1000, a.dod, a.eol, a.rte,
                             a.crate_h, a.initial_soc, a.generator_kw)
                rows.append(summarize(r, a.kwh_per_liter))
                if first and a.export:
                    np.savetxt(a.export, np.column_stack([r["pv"], r["load"], r["direct"], r["dis"], r["gen"], r["unserved"], r["cur"], r["soc"]]),
                               delimiter=",", header="pv_kw,load_kw,pv_to_load_kw,battery_discharge_kw,generator_kw,unserved_kw,curtailed_kw,soc_kwh", comments="")
                    first = False
            m = {k: float(np.mean([x[k] for x in rows])) for k in rows[0]}
            worst7 = max(x["worst_7d_mwh"] for x in rows)
            worst14 = max(x["worst_14d_mwh"] for x in rows)
            print("%8.1f %8.1f | %8.1f %8.2f %9.3f %9.0f %6d %7d %9.0f %9.0f %10.0f %10.0f %11.0f" % (
                pv, b, m["renewable_pct"], m["generator_gwh"], m["unserved_load_gwh"],
                m["generator_peak_kw"], m["gen_hours"], max(x["longest_run_h"] for x in rows),
                worst7, worst14, worst7 * 1000 / a.kwh_per_liter,
                worst14 * 1000 / a.kwh_per_liter, m["fuel_year_liters"]))
    print("\nNote: starting SOC is zero by default. Synthetic weather is for scoping only.")
    print("Generator output is unlimited unless --generator-kw is supplied; unserved energy is then reported.")
    print("7d/14d fuel values are worst simulated windows; annual fuel is the simulated-year total.")
    print("Fuel estimates depend on the assumed kWh/liter and exclude reserve, outages, degradation, and delivery constraints.")


if __name__ == "__main__":
    main()
