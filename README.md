# Self-Sustaining Data Center Energy

**A brownfield retrofit program for reducing data-center energy costs, emissions, grid dependence, and delivery time—while keeping existing facilities operating.**

The goal is to retrofit the data centers that already exist, not assume every operator can wait years for a new facility. Reuse sound infrastructure, add modular energy systems in phases, and move repeatable work off-site where possible.

“Self-sustaining” is an engineering target, not a claim of free or unlimited energy. Annual renewable matching, 24/7 clean-energy matching, and the ability to operate during a grid outage are different tests. This project measures them separately.

## Start here

1. Read the [Brownfield Retrofit Playbook](RETROFIT_PLAYBOOK.md).
2. Review the [pilot site design basis](PILOT_SITE_DESIGN.md) and [candidate selection note](PILOT_CANDIDATE_SELECTION.md).
3. Copy [example facility inputs](examples/sample_site.json) and replace the sample values with measured site data.
4. Run the [annual retrofit planner](tools/retrofit_planner.py):

       python tools/retrofit_planner.py examples/sample_site.json

5. Try the [hourly profile example](examples/hourly_profile_sample.csv) with the [hourly model settings](examples/hourly_model_config.json):

       python tools/hourly_energy_model.py examples/hourly_profile_sample.csv examples/hourly_model_config.json

6. Use the [facility assessment template](templates/facility-assessment.md) to collect verified site information.

## Run the tests

**Requirements:** Python 3.11 or newer. The tools and tests use only Python's standard library; no package installation is needed.

From the repository root, run:

       python -m unittest discover -s tests -v

To save the hourly summary and each hourly result to a JSON file:

       python tools/hourly_energy_model.py examples/hourly_profile_sample.csv examples/hourly_model_config.json --output hourly-results.json

GitHub Actions runs the same test suite when code is pushed or a pull request is opened.

## What this project is building

- A repeatable retrofit method that keeps healthy electrical, cooling, UPS, and backup infrastructure where safe.
- Modular generation, storage, controls, and cooling packages.
- Faster delivery through parallel surveys and approvals, prefabricated skids/panels, factory testing, and planned maintenance-window tie-ins.
- Energy models that separate annual renewable coverage, hourly clean supply, battery autonomy, and grid dependence.
- Evidence from real meter data—not unsupported performance claims.

## Energy independence: four separate measures

| Measure | What it proves | What it does not prove |
|---|---|---|
| Annual renewable coverage | Annual renewable MWh compared with annual facility use | Clean power is available every hour |
| Hourly clean-energy coverage | Clean supply matches demand hour by hour | The site can safely island |
| Battery autonomy | Estimated time batteries can support a stated critical load | Batteries can power the site indefinitely |
| Islanding capability | An approved microgrid can separate and operate safely | The site has enough energy for an unlimited outage |

## Working models

The annual planner estimates facility energy, on-site solar production, contracted renewable and firm-clean supply, annual coverage and shortfall, and simplified battery autonomy.

The hourly model simulates consecutive hourly demand and clean supply. It uses clean supply first, charges the battery only from clean-energy surplus, then discharges it against later shortfalls while preserving the configured reserve. It reports clean energy delivered, grid imports, unserved load, curtailed clean energy, battery losses, and state of charge.

The hourly CSV must contain one row per consecutive hour and these columns: `timestamp`, `facility_load_mw`, `onsite_renewable_mw`, `contracted_renewable_mw`, and `firm_clean_mw`. Use consistent ISO timestamps. A full non-leap year has 8,760 rows; a full leap year has 8,784. Shorter profiles are useful for checking behavior but must not be presented as annual results.

Contracted and firm clean supply are treated as available in the exact hours entered. Grid charging, generator dispatch, sub-hourly peaks, weather forecasting, degradation, and price optimization are not modelled. Both tools are screening models—not an electrical design, utility dispatch model, solar-resource assessment, or performance guarantee. Replace sample inputs with verified site data.

## Existing engineering reference

The repository also contains 14 engineering guides covering facility assessment, electrical systems, renewables, storage, cooling, controls, equipment, construction, safety, finance, and testing. They are planning references, not stamped construction documents or proof of a commissioned system.

## Development status

- **Added in this branch:** brownfield retrofit playbook, annual screening calculator, hourly clean-energy and battery screening model, example inputs, automated unit tests, and GitHub Actions test workflow.
- **Not yet established:** pilot site, verified interval load data, site-specific renewable resource, vendor quotations, utility approval, engineered drawings, construction, or measured operating results.
- **Next proof point:** replace the short demonstration profile with a complete year of verified facility and supply data, then review the results alongside a qualified site engineering study.

## Safety

All electrical interconnection, protection, islanding, battery fire protection, structural loading, cooling, and life-safety design must be reviewed and approved by qualified professionals under the actual site's applicable codes and requirements. Do not disconnect from the grid or alter UPS, generator, or protection systems based on these planning tools.

## License

See [LICENSE](LICENSE).
