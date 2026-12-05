# Data Center Energy Resilience and Self-Sustaining Systems

## Purpose and scope

This repository is a planning and engineering reference for evaluating data-center energy systems, including facility efficiency, on-site generation, storage, utility interaction, controls, backup resources, construction, and acceptance. It is not a site design, a sizing result, a permit package, or a substitute for the authority having jurisdiction (AHJ), utility, equipment vendors, or licensed engineers of record.

The Chicago data-center material supplied with this project is an example for scoping only. It does not establish a project location, climate basis, load, equipment choice, or design requirement. Any figures in the supplied sizing material are illustrative inputs until replaced and verified with site-specific data.

## How to use the references

Keep the documents’ responsibilities distinct:

| Resource | Owns | Use |
|---|---|---|
| This guide | Project intent, boundaries, navigation, and decision sequence | Orient the team and agree what “self-sustaining” means |
| `docs/01-national-design-basis.md` | Design basis, objectives, assumptions, and decision gates | Define the criteria before detailed design |
| `docs/02-facility-assessment.md` | Evidence collection and baseline | Establish actual facility, utility, and resource inputs |
| `docs/03`–`docs/07` | Discipline engineering methods | Develop electrical, generation, storage, cooling, and controls concepts |
| `docs/08-equipment-specifications.md` | Vendor-neutral procurement data requirements | Convert approved design criteria into bid/equipment requirements |
| `docs/09-construction-installation.md` | Delivery and construction sequencing | Plan execution and handover |
| `docs/10-safety-compliance.md` | Safety, code, and authority coordination | Identify project-specific obligations and approvals |
| `docs/11-financial-model.md` | Cost, cash-flow, fuel, and carbon comparison | Compare alternatives using documented assumptions |
| `docs/12-testing-acceptance.md` | Commissioning and performance evidence | Verify approved requirements and record deviations |
| `docs/13-drawings-templates.md` | Drawing/document control conventions | Prepare coordinated design and record documents |
| `docs/14-site-checklist.md` | Master lifecycle gate tracker | Track completion; detailed procedures remain in their owning documents |
| `templates/` | Blank data capture and tracking forms | Record facility evidence, equipment, and test outcomes |

The supplied spreadsheet and PDFs are reference snapshots, not files in this repository. The handbook informs sizing and delivery workflow; the playbook informs governance, engineering/design reviews, and operating-level choices; the workbook illustrates how assumptions, calculations, dispatch, checks, and cost outputs can be organized. Follow the documents in this repository for topic ownership and use the supplied references as supplementary material.

## Define the outcome before sizing

“Self-sustaining” is not a single technical condition. State the required operating boundary and evidence explicitly:

- **Grid-connected renewable matching:** distinguish annual energy matching from hourly matching; neither by itself demonstrates island operation.
- **Island-capable operation:** define the critical load, transition and operating conditions, duration, and restoration behavior to be demonstrated.
- **Level 4A fuel-backed self-sustaining microgrid:** identify fuel supply, storage, runtime, replenishment, emissions, and contingency assumptions.
- **Level 4B fuel-free microgrid:** demonstrate the required service without relying on fuel-backed generation under the stated design conditions.

These are different objectives, not interchangeable labels. The referenced framework distinguishes grid-connected operation, annual and hourly renewable matching, island capability, and the Level 4A/4B pathways. Use the playbook's exact criteria when assigning a numbered level; this repository does not redefine its thresholds. A fuel-backed system is not necessarily zero-carbon or fuel-independent. Agree which loads, time horizon, weather conditions, reliability criteria, and boundary (facility, campus, or contracted supply) are in scope before comparing options. Do not assign a level based only on annual renewable percentage.

## Recommended project sequence

1. **Set objectives and constraints.** Agree operating outcome, critical loads, resilience boundary, reliability, emissions, water, space, schedule, and budget constraints. Record assumptions and decision owners.
2. **Establish the baseline.** Gather interval utility data, bills and tariffs, electrical one-lines, IT and cooling loads, equipment records, weather/resource data, and operating constraints. Record data source, period, units, and confidence.
3. **Screen options.** Compare efficiency, grid-connected generation, storage, island-capable architectures, and fuel/no-fuel pathways. Use screening models only to narrow alternatives.
4. **Develop and validate sizing.** Replace illustrative or synthetic inputs with measured, vendor-confirmed, and site-specific data. Test representative and adverse conditions; document limitations and sensitivities.
5. **Engineer and procure.** Complete discipline studies, code/utility coordination, hazard reviews, drawings, specifications, cost estimates, and required approvals before procurement or construction.
6. **Build, commission, and operate.** Use approved construction documents, defined acceptance criteria, integrated testing, operator training, and a measured performance baseline.

## Modeling and data discipline

The supplied sizing toolkit is an organizing aid, not a certified design tool. Its example facility mix and sizing values must not be treated as project inputs. In that workbook, blue cells are editable inputs, yellow cells indicate open/placeholder items, and the intended review path is `Load`, `Electrical`, `Cooling`, `PV_BESS`, `Microgrid`, `Fuel_Carbon`, then `Checks`. Its 8,760-hour dispatch uses synthetic solar data; replace that series with quality-controlled, site-specific hourly weather/generation data before relying on dispatch or autonomy conclusions.

Document units, source, timestamp/period, uncertainty, and responsible reviewer for every material input. Reconcile annual energy totals with interval data, and reconcile IT, cooling, and facility loads to utility-meter records. Label screening results as screening results. Resolve every failed check; do not hide it by changing assumptions without recording the reason.

## Engineering authority and limitations

Codes, standards, tariffs, incentives, interconnection rules, and equipment availability vary by location and change over time. Confirm applicable editions and requirements with the AHJ, utility, qualified design professionals, and current vendor documentation. Use a licensed engineer of record for final design and sealed calculations where required. Obtain appropriate fire, structural, environmental, and operational reviews for the selected site and technology.

No project-specific performance, cost, reliability, carbon, or schedule target is guaranteed here. Set acceptance thresholds from approved project requirements, contracts, operating constraints, and verified design data.

## Repository map

- [Technical guides](./docs/) — discipline guidance and project gates
- [Templates](./templates/) — blank facility, equipment, and test records
- [Quick reference](./QUICK_REFERENCE.md) — task-to-document index
- [Implementation summary](./IMPLEMENTATION_SUMMARY.md) — documentation status and boundaries
- [Project structure](./PROJECT_STRUCTURE.txt) — current tracked layout

## License

See [LICENSE](./LICENSE) for use and redistribution terms.
