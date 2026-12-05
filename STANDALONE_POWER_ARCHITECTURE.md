# Standalone Data Center Power Architecture

**Project direction:** Develop a modular power plant that can be retrofitted into existing data centers, reduce dependence on the utility grid, and—where the site design and operating evidence support it—run independently of the grid.

This is a proposed engineering direction, not a claim that the current project already provides standalone power. The technologies needed for a system of this kind exist today. The challenge is integrating and sizing them for a specific facility, proving reliability, and delivering the retrofit safely and economically.

## 1. The target

The long-term target is a **modular, site-adaptable data-center power plant** with three operating capabilities:

1. **Grid-connected:** Operates alongside the utility, reducing grid purchases and supporting the facility.
2. **Grid-independent:** Can disconnect from the utility and supply the defined facility loads for a specified duration, provided generation, storage, controls, protection, and operating procedures have been designed and tested for island operation.
3. **Expandable:** Adds generation, storage, and conversion modules as facility demand grows, subject to site constraints and engineering approval.

Grid-independent does not automatically mean renewable-only. A design that relies on fuel-based generation still depends on fuel deliveries and storage. The energy sources and their dependencies must be stated plainly.

## 2. Proposed system architecture

| Layer | Function | Design questions |
|---|---|---|
| On-site generation | Solar, wind, and other suitable local resources supply energy. | What can the site generate by hour and season? Is there enough roof or land? |
| Firm generation | A dependable source covers prolonged renewable shortages and supports reliability. Options may include suitable geothermal, fuel-based generation, or other site-appropriate firm resources. | What is available locally, permitted, maintainable, and acceptable for emissions and fuel security? |
| Short-duration storage | Batteries respond quickly to load changes, bridge transitions, and cover short supply gaps. | What power (MW), energy (MWh), reserve, efficiency, and redundancy are required? |
| Long-duration storage | Stores energy for longer periods when technically and economically appropriate. | What duration is needed, and is it better than adding firm generation? |
| Power conversion and distribution | Inverters, transformers, switchgear, UPS equipment, protection, and distribution deliver power at required quality and voltage. | Can existing equipment be reused safely? What must be replaced or added? |
| Microgrid controls | Coordinate generation, storage, grid connection, islanding, load management, alarms, and restoration. | Can the system transition safely and remain stable under expected faults and load changes? |
| Cooling and essential services | Includes cooling, pumps, controls, network, security, and other facility loads. | Which loads are critical, and how are they supplied during an outage? |

No single technology should be assumed to solve every site. Solar and wind output vary. Batteries have finite stored energy. Long-duration storage and firm generation have different costs, constraints, emissions, and maturity. The design should compare combinations rather than prescribe one universal mix.

## 3. Energy independence must be defined

These are separate performance claims and must not be treated as interchangeable:

- **Annual renewable coverage:** Renewable energy over a year compared with annual facility consumption.
- **Hourly clean-energy matching:** Clean energy available in each hour compared with facility demand.
- **Grid-independent operation:** The facility can disconnect safely and operate as an islanded microgrid.
- **Specified autonomy:** The system can serve a defined load for a defined period without utility supply or replenishment.
- **Fuel independence:** The system does not rely on ongoing fuel deliveries. This is a much stronger claim and is not achieved by simply adding a generator.

A credible design states the load served, duration, weather assumptions, reserve, maintenance assumptions, and what happens when a component fails.

## 4. How to size a real system

Start with real facility measurements, not generic assumptions.

### Required site information

- At least 12 months of facility interval demand, preferably 15-minute data.
- Separate IT, cooling, and other major load information where available.
- Peak, average, minimum, and critical-load demand.
- Existing utility service limits, tariffs, outage history, and interconnection conditions.
- Existing UPS, generators, switchgear, transformers, protection, and cooling equipment.
- Roof and land availability, structural limits, noise constraints, water needs, and local weather.
- Hourly and seasonal renewable resource estimates.
- Candidate equipment specifications, availability, warranties, service requirements, and vendor quotations.
- Site operating constraints and acceptable maintenance/cutover windows.

### Required calculations

1. Build an hourly demand and supply profile for a full year.
2. Model consecutive low-renewable periods, not just average conditions.
3. Size battery power in MW and usable energy in MWh separately.
4. Include efficiency losses, reserve requirements, degradation, temperature effects, and replacement.
5. Evaluate firm generation capacity, ramping, fuel or resource availability, maintenance, and emissions.
6. Test equipment outages, extreme weather, abrupt load changes, and safe restoration.
7. Report grid imports, unserved energy, renewable curtailment, fuel consumption, emissions, and total lifecycle cost.
8. Run sensitivity cases for load growth, weather variation, equipment failure, and cost changes.

The current hourly model is an initial screening tool. It does not yet model generator dispatch, grid charging, sub-hourly transients, degradation, detailed protection, or optimized economics. Its sample profile is illustrative only. Do not use it as a final system-sizing or safety tool.

## 5. Brownfield retrofit and faster delivery

The retrofit method should preserve sound existing infrastructure where qualified engineering checks confirm it is suitable.

Potential schedule improvements include:

- Surveying the facility and designing modular packages in parallel.
- Prefabricating battery, inverter, switchgear, and control skids off-site where appropriate.
- Factory testing equipment and control logic before delivery.
- Reusing existing conduits, rooms, transformers, UPS, cooling, or distribution only after condition and capacity checks.
- Planning electrical tie-ins around approved maintenance windows.
- Using staged commissioning, temporary capacity where needed, and documented rollback plans.

These measures may reduce on-site work and disruption. They do not yet prove a specific schedule saving. The project must compare a real retrofit schedule with a credible conventional baseline.

## 6. Development stages

### Stage 1 — Desktop reference design
Define a reference facility, document assumptions, map the architecture, and identify the information needed from a real site. Do not present a reference site as a customer or approved pilot.

### Stage 2 — Data-backed feasibility
Obtain authorized facility data and site constraints. Run full-year hourly analysis, compare generation/storage combinations, and produce preliminary cost and schedule ranges.

### Stage 3 — Concept engineering
Have qualified electrical, mechanical, structural, fire-protection, controls, and utility-interconnection professionals review the proposed design. Develop one-lines, protection concepts, equipment layouts, hazard reviews, and permitting paths.

### Stage 4 — Pilot proposal
Secure a willing site owner, access permissions, utility engagement, vendor quotations, and a costed installation and commissioning plan. Define measurable acceptance tests before construction.

### Stage 5 — Demonstration and independent review
Measure energy, availability, transitions, grid imports, fuel use, emissions, operating costs, construction duration, and any unserved load. Have results reviewed independently before making performance claims.

## 7. What is available today—and what remains unproven

**Available today:** Commercial solar and wind equipment, battery energy storage, UPS systems, generators and other firm-generation technologies, microgrid controllers, switchgear, and power-conversion equipment.

**Not established by this repository:** A selected pilot site, validated full-year site data, a complete engineered design, vendor-backed pricing, utility and authority approvals, construction, commissioning, or measured standalone operation.

The opportunity is to integrate existing technologies into a repeatable brownfield retrofit system—not to claim a new energy source or perpetual power.

## 8. Safety and engineering boundary

This document is a concept and development guide, not construction documentation. Electrical interconnection, islanding, protection coordination, grounding, arc-flash, battery fire protection, structural loading, cooling, fuel systems, emissions, and life-safety requirements must be designed and approved by qualified professionals for the actual site and jurisdiction.

Do not disconnect a facility from the grid or modify UPS, generator, switchgear, protection, or cooling systems based on this document or the project's screening tools.

## 9. Immediate next proof point

The most valuable next input is a willing facility's authorized 12-month interval load data plus an inventory of its existing electrical and cooling infrastructure. With those inputs, the project can move from a generic architecture to a site-specific comparison of:

- Grid-connected hybrid operation.
- Island-capable operation for a defined critical load and duration.
- A more ambitious grid-independent design.

The result should identify the required equipment, footprint, operating dependencies, estimated cost, implementation sequence, and the evidence still needed before any performance guarantee.
