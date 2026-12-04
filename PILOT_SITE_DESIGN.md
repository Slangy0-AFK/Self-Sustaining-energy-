# Pilot Retrofit Design — Site 0

**Status: preliminary design basis and data request. Not a site-approved engineering design.**

This file is separate from the general retrofit playbook. It defines how the first real data-center retrofit pilot will be selected, measured, sized, and delivered. No facility has yet been selected and no site measurements have been supplied. Numerical values must remain blank or explicitly marked as examples until verified.

## 1. Pilot objective

Demonstrate that an operating data center can add energy generation, storage, and intelligent controls in phases while retaining safe operation of its existing electrical and cooling infrastructure.

The pilot must pursue two outcomes independently:

- **Shorter retrofit delivery:** reuse sound assets, standardize interfaces, prefabricate equipment, complete reviews in parallel, and schedule tie-ins during approved maintenance windows.
- **Greater energy independence:** reduce energy use, add renewable supply, add appropriately sized storage and firm clean supply where needed, and prove the level of grid independence achieved.

A faster installation is not a success if it reduces reliability, safety, maintainability, or future expansion capability.

## 2. Pilot site selection

Choose an existing facility that has:
- an engaged owner/operator and permission to access operating and utility data;
- at least 12 months of utility bills and preferably 15-minute interval meter data;
- existing one-line diagrams and equipment records;
- a clear definition of critical loads and required outage autonomy;
- a feasible location for generation and battery equipment;
- a utility willing to review the proposed interconnection;
- a retrofit scope that can be isolated from critical operations.

Avoid choosing a site solely because it has a large roof or low electricity price. Electrical constraints, fire access, utility export limits, structural capacity, and the operating team's ability to support commissioning can dominate feasibility.

## 3. Site information required

Complete this section with measured or documented information. Write "Unknown" where information is not available; do not estimate silently.

| Input | Required site value | Evidence / source |
|---|---|---|
| Facility name and address | Needed | Owner/operator confirmation |
| Utility and service voltage | Needed | Utility bill and one-line |
| Annual facility electricity use (MWh) | Needed | 12 months of bills / meter data |
| Peak demand (MW) | Needed | Interval meter data |
| Average facility load (MW) | Needed | Interval meter data |
| IT load (MW) | Needed | IT metering / BMS |
| Cooling and mechanical load (MW) | Needed | Submetering / BMS |
| Other facility load (MW) | Needed | Submetering / load study |
| Critical load (MW) and definition | Needed | Operator / electrical engineer |
| Required autonomy (hours) | Needed | Owner risk and continuity target |
| Existing UPS topology and capacity | Needed | Drawings and equipment records |
| Generator capacity, fuel and runtime limits | Needed | Equipment records and operating policy |
| Switchgear, transformer and bus ratings | Needed | Approved one-line / nameplates |
| Roof / canopy / land area | Needed | Survey |
| Structural capacity and condition | Needed | Structural engineer |
| Solar resource and shading | Needed | Site-specific resource assessment |
| Battery siting, fire access and setbacks | Needed | Site survey / fire review |
| Utility import/export limits | Needed | Utility written response |
| Tariff and demand charges | Needed | Utility tariff |
| Planned IT growth | Needed | Owner forecast |
| Availability and maintenance constraints | Needed | Operations team |

## 4. Baseline and measurement plan

Before selecting equipment:
1. Obtain 12 months of interval facility demand, preferably 15-minute or finer.
2. Separate IT, cooling, and other major loads where meters allow.
3. Record peak demand, load factor, seasonal patterns, and known operating events.
4. Record power quality and existing UPS/generator operating constraints.
5. Establish a baseline weather and IT-workload context for comparing cooling and efficiency improvements.
6. Identify missing measurements and install temporary metering if needed.
7. Have the operator and qualified engineer approve the baseline.

Deliverable: a traceable baseline dataset, data-quality note, load profile, peak-load summary, and list of assumptions.

## 5. Candidate retrofit architecture

The first pilot should remain grid-connected unless and until an engineered and approved microgrid/islanding design is completed.

Candidate building blocks:
- **Efficiency layer:** cooling controls, airflow/containment improvements, pump/fan optimization, and other measures justified by measured data.
- **Renewable layer:** rooftop, canopy, or nearby on-site generation where site conditions allow; off-site renewable procurement may supplement it but must be reported separately.
- **Storage layer:** modular battery energy storage with a separately checked MW power rating, usable energy, reserve, degradation allowance, fire protection, and replacement plan.
- **Power interface:** engineered inverter/PCS, transformers if required, switchgear interface, relays, metering, and protection coordination.
- **Control layer:** energy-management system for monitoring and dispatch; microgrid controller only if islanding is approved.
- **Existing assets:** retain existing utility service, UPS, generators, and cooling equipment where condition, capacity, and engineering studies support reuse.

The actual point of connection and equipment ratings must come from site-specific studies. This document is not a one-line diagram.

## 6. Sizing method

### Annual energy

Annual facility MWh = average facility MW × 8,760.

### Renewable production

For solar, use a site-specific production model that accounts for location, orientation, shading, temperature, inverter losses, clipping, degradation, and availability. A generic kWh/kW-year value is suitable only for an early screen.

### Storage energy and power

Size battery energy (MWh) from the required load profile and autonomy objective, including usable state-of-charge range, reserve, efficiency, degradation, temperature, and auxiliary loads.

Separately size battery power (MW) for peak critical load, transient response, inverter limits, motor starts, UPS behavior, and protection requirements. Passing the MWh calculation does not prove adequate MW capability.

### Hourly and multi-day balance

Use an hourly or finer time-series model with at least one representative full year of demand and renewable resource data. Include low-renewable periods, seasonal effects, curtailment, charging losses, storage degradation, generator/fuel constraints if retained, and grid import/export limits.

A facility that matches annual consumption with renewable energy may still rely heavily on the grid at night or during low-resource periods. Long-duration storage or firm clean supply may be required for higher independence.

## 7. Delivery plan to reduce build time

| Workstream | Start condition | Output |
|---|---|---|
| Site data and baseline | Owner grants data access | Verified load and constraints package |
| Electrical and protection review | Existing one-line available | Reuse assessment and connection options |
| Structural and civil review | Roof/land survey available | Approved equipment locations |
| Fire and safety review | Candidate battery technology/site known | Fire strategy and authority requirements |
| Utility engagement | Preliminary concept and load data ready | Interconnection path, studies and limits |
| Vendor package development | Interface requirements stable | Comparable modular equipment proposals |
| Off-site fabrication | Approved design released | Factory-tested skids, panels and controls |
| Site enabling works | Permits and construction plan approved | Pads, conduits, access and monitoring |
| Planned cutover | Switching and rollback plans approved | Controlled tie-in during approved window |
| Commissioning | Installation inspections passed | Test records and operator handover |

Run workstreams in parallel where dependencies allow. Do not claim a schedule reduction until the pilot's baseline schedule and actual critical path are measured.

## 8. Required engineering and approvals

Before procurement release or construction, qualified professionals must complete and approve the applicable:
- electrical load flow, short-circuit, arc-flash, grounding, protection coordination, and interconnection studies;
- structural assessment and equipment anchorage;
- battery hazard analysis, fire protection, emergency response, and separation/access review;
- controls, communications, cybersecurity, and fail-safe review;
- cooling and heat-rejection assessment;
- environmental, building, fire, electrical, and utility approvals;
- outage, switching, commissioning, and rollback plans.

The utility and authorities having jurisdiction determine applicable requirements. Do not assume an existing UPS or standby generator can support intentional island operation.

## 9. Commissioning and acceptance

Acceptance must include documented tests for:
- metering accuracy and energy-flow reconciliation;
- generation and inverter operation;
- battery charge/discharge limits, alarms, emergency shutdown, and protection;
- controller fail-safe behavior and loss-of-communications response;
- interaction with existing UPS, generators, switchgear, and cooling;
- grid-loss and restoration behavior only where explicitly approved;
- cybersecurity access, logging, backups, and recovery;
- operator training, maintenance procedures, spares, and emergency response.

No live switching or islanding test should be attempted outside approved procedures and qualified supervision.

## 10. Pilot scorecard

Report at minimum:
- retrofit duration from approved notice-to-proceed to accepted operation;
- planned versus actual outage and cutover hours;
- capital cost and cost per added kW / kWh;
- annual facility energy and peak demand before/after;
- renewable MWh generated on-site and procured off-site, reported separately;
- hourly clean-energy matching percentage;
- grid imports, exports, and peak import;
- battery usable MWh, MW capability, round-trip efficiency, and measured autonomy under defined conditions;
- cooling energy and PUE or other agreed efficiency measure, with methodology;
- reliability events, safety incidents, and maintenance burden.

Do not publish a "self-sustaining" claim without stating the measurement boundary, time period, operating conditions, and evidence.

## 11. Decision gates

- **Gate 1 — Site qualified:** owner access, data availability, constraints, and pilot objectives accepted.
- **Gate 2 — Feasibility complete:** baseline verified; candidate architecture and energy model reviewed; utility path understood.
- **Gate 3 — Design authorized:** engineering studies, permits, fire strategy, procurement scope, and cost/schedule estimate approved.
- **Gate 4 — Ready to install:** factory tests passed; site works complete; switching and rollback plans signed.
- **Gate 5 — Accepted:** commissioning passed; operators trained; metering and reporting active.
- **Gate 6 — Performance proven:** representative operating data validates energy, reliability, and schedule claims.

## 12. Current blockers and next action

**The pilot cannot yet be sized as a real facility design because the project does not have a named site or verified site data.** The repository's sample facility values are illustrative only and must not be treated as a proposed installation.

To advance this file, the project owner must supply:
1. the candidate data center's city and state (or country);
2. 12 months of electricity use and preferably interval load data;
3. peak and average facility load, plus critical load and desired autonomy;
4. existing UPS, generator, switchgear, and utility service information;
5. roof/land availability and any known utility or fire constraints.

Until these are supplied, equipment sizes, costs, construction duration, and independence claims remain TBD.

---
**Engineering notice:** This is a pilot-development brief and data-collection basis. It is not a stamped design, construction package, protection study, permit, or operating procedure. Site-specific work requires qualified engineering, utility coordination, and authority approval.
