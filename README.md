# Self-Sustaining Data Center Energy

**A brownfield retrofit program for modular, grid-connected and potentially grid-independent data-center power—designed to reduce energy costs, emissions, grid dependence, and delivery time while keeping existing facilities operating.**

The goal is to retrofit the data centers that already exist, not assume every operator can wait years for a new facility. Reuse sound infrastructure, add modular energy systems in phases, and move repeatable work off-site where possible.

The long-term direction is a **modular standalone power plant for existing data centers**: a system that combines on-site generation, storage, suitable firm power, power conversion, and microgrid controls. It should be able to work with the utility or, where the site-specific design proves it safe and reliable, operate independently. This is an engineering target—not a claim that the current project already provides standalone power.

“Self-sustaining” is an engineering target, not a claim of free or unlimited energy. Annual renewable matching, 24/7 clean-energy matching, grid-independent operation, and independence from fuel deliveries are different tests. This project measures them separately.

## Start here

1. Read the [Standalone Power Architecture](STANDALONE_POWER_ARCHITECTURE.md) for the proposed long-term system direction.
2. Read the [Brownfield Retrofit Playbook](RETROFIT_PLAYBOOK.md).
3. Review the [pilot site design basis](PILOT_SITE_DESIGN.md) and [candidate selection note](PILOT_CANDIDATE_SELECTION.md).
4. Copy [example facility inputs](examples/sample_site.json) and replace the sample values with measured site data.
5. Run the [annual retrofit planner](tools/retrofit_planner.py):

       python tools/retrofit_planner.py examples/sample_site.json

6. Try the [hourly profile example](examples/hourly_profile_sample.csv) with the [hourly model settings](examples/hourly_model_config.json):

       python tools/hourly_energy_model.py examples/hourly_profile_sample.csv examples/hourly_model_config.json

7. Use the [facility assessment template](templates/facility-assessment.md) to collect verified site information.

## Target system: a modular data-center power plant

The project is moving beyond energy-cost reduction alone toward a modular power plant that can be added to existing facilities. The proposed system has these layers:

- **Generation:** On-site solar, wind, and other suitable local resources.
- **Firm power:** A dependable source for prolonged renewable shortages, selected for the actual site's resource, permitting, fuel security, emissions, and service requirements.
- **Storage:** Batteries for fast response and shorter gaps, with long-duration storage evaluated where it makes technical and economic sense.
- **Power infrastructure:** Inverters, transformers, switchgear, UPS, protection, and distribution.
- **Microgrid controls:** Coordinate supply, storage, grid connection, safe islanding, and restoration.
- **Facility services:** Include cooling and other essential loads, not just IT equipment.

The intended operating modes are grid-connected, grid-independent for a defined load and duration, and expandable in modules. A grid-independent system is not automatically renewable-only or fuel-independent. See [Standalone Power Architecture](STANDALONE_POWER_ARCHITECTURE.md) for the design questions, stages, and limitations.

## Run the tests

**Requirements:** Python 3.11 or newer. The core planner and hourly model use only Python's standard library. The separate microgrid dispatch simulator requires NumPy; install it with `python -m pip install -r requirements-microgrid.txt`.

From the repository root, run:

       python -m unittest discover -s tests -v

To save the hourly summary and each hourly result to a JSON file:

       python tools/hourly_energy_model.py examples/hourly_profile_sample.csv examples/hourly_model_config.json --output hourly-results.json

GitHub Actions runs the same test suite when code is pushed or a pull request is opened.

## Roadmap reality check

See [ROADMAP_REALITY_CHECK.md](ROADMAP_REALITY_CHECK.md) for a candid status review, evidence gaps, engineering and commercial risks, and the go/no-go plan for moving from screening tools to a real pilot. It separates demonstrated results from targets and unverified claims.

## What this project is building

- A repeatable retrofit method that keeps healthy electrical, cooling, UPS, and backup infrastructure where safe.
- A modular power-plant architecture combining generation, storage, firm supply, power conversion, and microgrid controls.
- Faster delivery through parallel surveys and approvals, prefabricated skids/panels, factory testing, and planned maintenance-window tie-ins.
- Energy models that separate annual renewable coverage, hourly clean supply, battery autonomy, and grid dependence.
- A staged path from grid-connected operation to tested island capability, where site conditions support it.
- Evidence from real meter data—not unsupported performance claims.

## Energy independence: separate measures

| Measure | What it proves | What it does not prove |
|---|---|---|
| Annual renewable coverage | Annual renewable MWh compared with annual facility use | Clean power is available every hour |
| Hourly clean-energy coverage | Clean supply matches demand hour by hour | The site can safely island |
| Battery autonomy | Estimated time batteries can support a stated critical load | Batteries can power the site indefinitely |
| Islanding capability | An approved microgrid can separate and operate safely | The site has enough energy for an unlimited outage |
| Fuel independence | The system can operate without ongoing fuel deliveries | This is achieved merely by adding a generator |

## Working models

The annual planner estimates facility energy, on-site solar production, contracted renewable and firm-clean supply, annual coverage and shortfall, and simplified battery autonomy.

The hourly model simulates consecutive hourly demand and clean supply. It uses clean supply first, charges the battery only from clean-energy surplus, then discharges it against later shortfalls while preserving the configured reserve. It reports clean energy delivered, grid imports, unserved load, curtailed clean energy, battery losses, and state of charge.\n\nThe separate microgrid dispatch simulator compares PV, battery and firm-generator combinations over 8,760 hourly steps. It can use synthetic weather for rough screening or user-supplied PV and load-shape CSV files. Synthetic weather is not a site forecast. Initial battery state of charge defaults to zero so the model does not receive free starting energy; if a nonzero initial SOC is supplied, that energy is counted as renewable-origin and must be justified. The optional `--generator-kw` setting limits firm-generator output and reports unserved load when that limit is insufficient. If omitted, generator output is unlimited, so the default run cannot establish a generator size or prove that all demand can be served. The model does not simulate generator outages, fuel delivery constraints, ramp rates, minimum loading, maintenance, sub-hourly load steps, or detailed microgrid protection and controls. Fuel estimates use the assumed kWh-per-liter value and do not include operating reserves. Its results are not a fuel guarantee or construction design.

The hourly CSV must contain one row per consecutive hour and these columns: `timestamp`, `facility_load_mw`, `onsite_renewable_mw`, `contracted_renewable_mw`, and `firm_clean_mw`. Use consistent ISO timestamps. A full non-leap year has 8,760 rows; a full leap year has 8,784. Shorter profiles are useful for checking behavior but must not be presented as annual results.

Contracted and firm clean supply are treated as available in the exact hours entered. Grid charging, generator dispatch, sub-hourly peaks, weather forecasting, degradation, and price optimization are not modelled. Both tools are screening models—not an electrical design, utility dispatch model, solar-resource assessment, or performance guarantee. Replace sample inputs with verified site data.

## Existing engineering reference

The repository also contains 14 engineering guides covering facility assessment, electrical systems, renewables, storage, cooling, controls, equipment, construction, safety, finance, and testing. They are planning references, not stamped construction documents or proof of a commissioned system.

## Development status

- **Added in this branch:** brownfield retrofit playbook, standalone power architecture direction, annual screening calculator, hourly clean-energy and battery screening model, example inputs, automated unit tests, and GitHub Actions test workflow.
- **Not yet established:** pilot site, verified interval load data, site-specific renewable resource, vendor quotations, utility approval, engineered drawings, construction, commissioning, or measured grid-independent operation.
- **Next proof point:** obtain authorized full-year facility interval data and an inventory of existing electrical and cooling infrastructure. Use these to compare grid-connected, island-capable, and more ambitious grid-independent configurations.

## Safety

All electrical interconnection, protection, islanding, battery fire protection, structural loading, cooling, and life-safety design must be reviewed and approved by qualified professionals under the actual site's applicable codes and requirements. Do not disconnect from the grid or alter UPS, generator, or protection systems based on these planning tools.

## License

See [LICENSE](LICENSE).
