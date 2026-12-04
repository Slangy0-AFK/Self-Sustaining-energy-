# Self-Sustaining Data Center Energy

**A brownfield retrofit program for reducing data-center energy costs, emissions, grid dependence, and delivery time—while keeping existing facilities operating.**

The goal is to retrofit the data centers that already exist, not assume every operator can wait years for a new facility. Reuse sound infrastructure, add modular energy systems in phases, and move repeatable work off-site where possible.

“Self-sustaining” is an engineering target, not a claim of free or unlimited energy. Annual renewable matching, 24/7 clean-energy matching, and the ability to operate during a grid outage are different tests. This project measures them separately.

## Start here

1. Read the [Brownfield Retrofit Playbook](RETROFIT_PLAYBOOK.md).
2. Review the [pilot site design basis](PILOT_SITE_DESIGN.md) and [candidate selection note](PILOT_CANDIDATE_SELECTION.md).
3. Copy [example facility inputs](examples/sample_site.json) and replace the sample values with measured site data.
4. Run the [retrofit planner](tools/retrofit_planner.py):

       python tools/retrofit_planner.py examples/sample_site.json

5. Use the [facility assessment template](templates/facility-assessment.md) to collect verified site information.

## Run the tests

**Requirements:** Python 3.11 or newer. The planner and tests use only Python's standard library; no package installation is needed.

From the repository root, run:

       python -m unittest discover -s tests -v

To run the planner against the example input:

       python tools/retrofit_planner.py examples/sample_site.json

The example is illustrative only. Replace it with measured facility data before using results for a site decision. The automated tests check calculation behavior and input validation; they do not validate an engineering design or prove real-world performance.

GitHub Actions runs the same test suite when code is pushed or a pull request is opened.

## What this project is building

- A repeatable retrofit method that keeps healthy electrical, cooling, UPS, and backup infrastructure where safe.
- Modular generation, storage, controls, and cooling packages.
- Faster delivery through parallel surveys and approvals, prefabricated skids/panels, factory testing, and planned maintenance-window tie-ins.
- A facility energy model that separates annual renewable coverage, firm clean supply, battery autonomy, and grid dependence.
- Evidence from real meter data—not unsupported performance claims.

## Energy independence: four separate measures

| Measure | What it proves | What it does not prove |
|---|---|---|
| Annual renewable coverage | Annual renewable MWh compared with annual facility use | Clean power is available every hour |
| Hourly clean-energy coverage | Clean supply matches demand hour by hour | The site can safely island |
| Battery autonomy | Estimated time batteries can support a stated critical load | Batteries can power the site indefinitely |
| Islanding capability | An approved microgrid can separate and operate safely | The site has enough energy for an unlimited outage |

## Working planner

The planner uses only Python's standard library. It estimates annual facility energy, on-site solar production, contracted renewable and firm-clean supply, annual coverage and shortfall, and simplified battery autonomy for a stated critical load.

Input checks reject missing or invalid numeric values, negative values, non-finite numbers, and out-of-range fractions. The planner is still an early screening calculator—not an hourly dispatch model, solar-resource assessment, electrical design, or guarantee. All sample inputs must be replaced with verified site data.

## Existing engineering reference

The repository also contains 14 engineering guides covering facility assessment, electrical systems, renewables, storage, cooling, controls, equipment, construction, safety, finance, and testing. They are planning references, not stamped construction documents or proof of a commissioned system.

## Development status

- **Added in this branch:** brownfield retrofit playbook, standard-library screening calculator, example input, automated unit tests, and GitHub Actions test workflow.
- **Not yet established:** pilot site, verified interval load data, site-specific renewable resource, vendor quotations, utility approval, engineered drawings, construction, or measured operating results.
- **Next proof point:** assess one real facility and validate an hourly energy model against interval meter data and a qualified engineering study.

## Safety

All electrical interconnection, protection, islanding, battery fire protection, structural loading, cooling, and life-safety design must be reviewed and approved by qualified professionals under the actual site's applicable codes and requirements. Do not disconnect from the grid or alter UPS, generator, or protection systems based on this planning tool.

## License

See [LICENSE](LICENSE).
