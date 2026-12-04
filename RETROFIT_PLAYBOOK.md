# Brownfield Data-Center Energy Retrofit Playbook

## Mission
Upgrade operating data centers in repeatable stages so existing infrastructure remains in service where safe, installation work is shortened where practical, and energy independence increases measurably. This is a retrofit-first program, not a new-build-only design.

## Define the outcome correctly
Measure four different outcomes:
1. **Efficiency:** less energy for the same IT service.
2. **Annual renewable coverage:** renewable MWh over a year divided by annual facility use.
3. **Hourly clean-energy coverage:** clean supply matches demand hour by hour, including seasonal constraints.
4. **Resilience:** approved ability to support a defined critical load for a defined outage duration.

Annual renewable matching is not 24/7 clean power and neither proves safe islanding. Retaining the grid can remain sensible for seasonal balancing and resilience.

## Retrofit-first rules
- Reuse healthy switchgear, transformers, UPS, generators, chillers, pumps, piping, and controls when condition and capacity studies support it.
- Prefer modular additions over wholesale replacement.
- Consider AC-coupled generation and storage as a candidate retrofit pattern, subject to site-specific electrical engineering.
- Use containerized or skid-mounted battery, inverter, transformer, and controls packages where access, fire, noise, structural, and code requirements allow.
- Standardize interfaces, telemetry, drawings, factory tests, commissioning scripts, and spare parts.
- Prefabricate skids, panels, cable assemblies, and controls off-site; factory-test before delivery.
- Run structural, electrical, fire, cooling, utility, cyber, environmental, and commercial reviews in parallel.
- Schedule tie-ins in approved maintenance windows with a documented rollback plan.
- Never bypass protection or compromise critical-power redundancy to save time.

## Reference architecture
Functional concept only—not an electrical one-line drawing:

    Utility <-> existing service/switchgear <-> data-center bus
                         |                       +-> existing UPS -> IT loads
                         |                       +-> cooling and facility loads
                         +-> metering/protection
    Solar/wind inverter(s) <-> AC microgrid bus <-> battery PCS/BESS
                                      |
                            energy/microgrid controller
                                      |
                       meters, forecasts, alarms, load priorities

Off-site renewable contracts and firm clean supply are accounted for separately from on-site generation. Grid-connected operation is the default. Islanding is a separate engineered and approved capability.

## Delivery stages

### A. Rapid site screen
Collect 12 months of utility bills and preferably 15-minute interval data; peak demand; IT and cooling loads; one-line diagrams; service capacity; UPS/generator details; equipment age; roof/land constraints; tariffs; outage history; and planned growth. Output a verified baseline, constraints register, missing-data list, and go/no-go decision. Monthly bills alone are not enough to size storage.

### B. Efficiency and reuse first
Review airflow containment, controls tuning, variable-speed drives where appropriate, pump/fan operation, cooling setpoints within manufacturer limits, leaks, and heat-reuse opportunities with an actual heat customer. Compare savings at similar IT load and weather. Do not compromise inlet conditions, humidity limits, redundancy, or service levels.

### C. Modular energy packages
Create site-selectable packages for:
- Generation: roof, carport, parking canopy, adjacent land, or off-site procurement.
- Storage: MWh, MW, usable range, reserve, fire protection, and replacement plan.
- Power: PCS/inverters, transformers, switchgear interfaces, relays, metering, and protection.
- Controls: energy-management controller, microgrid controller only if approved, forecasts, telemetry, alarms, and manual override.
- Cooling: targeted upgrades based on measured thermal and electrical data.

A package is not truly plug-and-play until site structural, electrical, fire, utility, controls, and commissioning reviews are complete.

### D. Parallel approvals and off-site build
Start utility pre-application, authority discussions, structural and fire reviews, procurement, and detailed engineering as early as allowed. Standardize interfaces but do not freeze protection settings or equipment ratings before site data is verified. Complete factory acceptance tests before delivery. Utility studies and long-lead equipment may still set the schedule; claim schedule savings only after measuring them.

### E. Phased installation
Complete civil works, equipment pads, conduits, enclosures, and non-critical monitoring first. Perform critical tie-ins only under approved outage and switching plans. Preserve existing UPS, generator, and utility protection. Define isolation boundaries, safe state, rollback steps, communications, and stop-work authority.

### F. Commission and prove
Test generation, storage, protection, controls, cooling, alarms, cybersecurity, emergency stop, grid-loss response, resynchronization, and restoration. Islanding tests require utility approval and qualified personnel. Compare metered energy flows to forecasts through representative and seasonal conditions.

## Screening calculations
Annual facility energy:
    average facility MW × 8,760 hours

Approximate annual solar energy:
    solar DC MW × site-specific annual kWh per kW

Annual renewable coverage:
    (on-site renewable MWh + contracted renewable MWh) / annual facility MWh

Simplified battery autonomy:
    deliverable battery MWh =
      nameplate MWh × usable fraction × (1 − reserve fraction) × discharge efficiency
    autonomy hours = deliverable battery MWh / critical load MW

This excludes temperature, aging, auxiliary loads, inverter limits, transients, and changing load. Battery MW rating must independently cover instantaneous critical demand. Detailed hourly simulation is required for design.

## What self-sustaining should mean
For every pilot, state the boundary and time period: annual renewable share; hourly clean-energy match; critical-load autonomy at a stated MW; approved islanding capability; annual imports/exports and peak import; and reliability outcomes. Solar plus a short-duration battery cannot be assumed to power a large site through extended low-resource periods. A viable portfolio may need on-site generation, off-site renewables, firm clean power, long-duration storage, demand flexibility, and grid support.

## Minimum data for a real design
- 12 months of interval demand (15-minute or finer preferred).
- Separate IT, cooling, and other major loads where available.
- Electrical one-line, service capacity, fault-current data, protection settings, UPS and generator information.
- Critical-load definition and required autonomy.
- Roof/land area, structural capacity, shading, and access.
- Site-specific hourly renewable resource data.
- Tariff, interconnection constraints, export limits, and outage history.
- Fire access, setbacks, noise, water, environmental constraints.
- Planned growth and availability requirements.

Missing inputs must be marked as assumptions, not silently guessed.

## Pilot success criteria
- Traceable baseline from meter data.
- Approved design, permits, and utility agreements.
- Passed cutover and commissioning tests.
- No unacceptable safety or reliability regression.
- Metered generation, consumption, storage losses, and grid exchange.
- Savings and coverage reported against baseline.
- Actual schedule, costs, repeatable package, and lessons documented.

## Engineering boundary
This is project-development guidance, not a stamped design, protection study, permit set, or operating procedure. Qualified engineers, the utility, and relevant authorities must approve site-specific designs and work.
