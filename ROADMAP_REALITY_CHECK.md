# Roadmap Reality Check and Proof Plan

**Purpose:** State plainly what the combined AI-and-energy direction has achieved, what remains an idea, and what evidence is required before making claims to operators, engineers, investors, or the public.

**Status:** Research and early engineering. This is not a validated commercial product, approved facility design, or investment case.

## 1. Executive assessment

The direction is technically plausible and worth testing: improve computing efficiency, use hardware from more than one supplier, reuse suitable data-center buildings and equipment, and add modular energy systems where they lower the total cost and improve reliability.

The pieces are not yet one proven system. The current repositories contain research code, tests, experiments, planning documents, and screening models. They do not demonstrate a complete AI service operating in a retrofitted facility on independently supplied power at a lower verified cost.

The strongest next move is not to add more big claims or more speculative features. It is to select one real facility, obtain permission and real operating data, build a measured baseline, and test one limited retrofit against it.

## 2. What exists now

### Energy and data-center retrofit work

The project includes:
- A brownfield retrofit playbook and preliminary pilot design basis.
- A proposed modular power architecture covering generation, firm supply, storage, power conversion, controls, cooling, and essential services.
- An annual energy screening calculator.
- An hourly clean-energy and battery screening model.
- A solar, battery, and firm-generator dispatch simulator with an optional generator output cap and unserved-load reporting.
- Automated tests and a GitHub Actions test workflow.

The working branch is `work/brownfield-data-center-retrofit`. It is deliberately separate from `main`.

These are useful development assets. Passing software tests shows that tested code behaves as expected for its test cases. It does not validate model assumptions against a real facility or certify an electrical design.

### AI efficiency and long-context work

The separate Zeta work has demonstrated a 100,000-token contiguous processing run at 10.7199 tokens/second with 56/56 integrity checkpoints passing and peak process memory of about 3.4 GiB on the recorded CPU setup.

That is evidence of sustained processing and checkpoint integrity for that specific setup. It is not proof of better model answers, unlimited context, lower cost per useful answer, or improved performance on large models.

The retrieval evidence is a material limitation: the original 100K retrieval audit was 0/8 exact answers, and separate shorter diagnostics were 0/3 and 0/4. The 200K processing result recorded elsewhere is not a governed retrieval result. These results must remain separate; successful stream processing must not be described as successful long-range recall.

The Recall/DeepTrace work is also a research and qualification effort, not yet evidence of a production-ready, broadly compatible retrieval service.

### What is not yet demonstrated

There is currently no verified:
- Customer site, facility access agreement, or authorized full-year interval data.
- Site-specific energy design, approved electrical drawings, utility approval, or construction package.
- 24/7 grid-independent operation, fuel independence, or operation through defined equipment failures.
- Measured reduction in construction time, capital cost, operating cost, emissions, or land use.
- End-to-end AI workload running on a multi-vendor refurbished hardware fleet at a measured lower cost per useful task.
- Safety improvement attributable to the combined AI stack in an independent evaluation.
- Paying customer, contracted revenue, or positive project economics.

A candidate reference site is not a selected pilot or a customer.

## 3. Reality check on the main claims

| Proposed claim | What can responsibly be said now | Evidence needed for a stronger claim |
|---|---|---|
| AI can become cheaper | The work explores ways to reduce compute and facility costs. | Matched workload tests and a complete cost per useful output, including hardware, power, cooling, staffing, maintenance, and replacement. |
| AI can be safer | The wider research includes evaluation and testing work. | Independent, repeatable safety evaluations showing measured improvements without hiding failure cases. |
| Less dependence on NVIDIA | Hardware-neutral design is a sensible goal. | The same workloads running correctly across at least two genuinely different accelerator platforms, with performance, power, software effort, and total cost compared. |
| Existing data centers can be reused | Retrofit and reuse may avoid some new construction. | Site surveys, condition assessments, equipment acceptance tests, and a real retrofit compared with a new-build alternative. |
| Land pressure can fall | Reusing existing sites could reduce demand for new sites. | A documented footprint comparison including power equipment, cooling, fuel/storage, setbacks, access, and permitting. It will not eliminate land or permitting needs. |
| Energy can be self-sustaining | A modular system could reduce grid dependence and may support island operation at a defined site. | Full-year site data, multi-day low-renewable cases, firm supply and fuel plans, failure cases, approved islanding design, and witnessed commissioning tests. |
| Construction can be faster | Prefabrication and staged work may shorten some site activities. | A measured schedule comparison with a conventional baseline, including design, permits, equipment lead times, outages, and commissioning. |
| The plan creates jobs | Construction and operation could require skilled local workers. | A project labor plan showing trade hours, roles, training, local hiring, and ongoing maintenance needs. |
| This can deflate an AI bubble safely | Lower real costs and more durable infrastructure could reduce some pressures. | This is a possible wider effect, not a controllable project outcome. A single project cannot guarantee market stability. |

## 4. The hard engineering gaps

The energy tools are screening tools. Before a design can be relied on, the work must include:

1. **Real load data:** At least 12 months of authorized 15-minute or finer facility demand, with IT, cooling, and other major loads separated where possible.
2. **Real supply data:** Site-specific hourly weather and generation estimates, with seasonal and multi-day low-resource periods.
3. **Battery reality:** Separate MW and MWh sizing; usable capacity at end of life; temperature, reserve, degradation, efficiency, fire protection, and replacement.
4. **Firm power:** Rated capacity, ramping, minimum loading, start time, outage rates, maintenance, fuel storage, delivery interruption, emissions, and permitting.
5. **Electrical safety:** Protection coordination, grounding, fault current, arc-flash, UPS interactions, islanding and resynchronization, black start, and safe restoration.
6. **Facility continuity:** Cooling, pumps, controls, network, security, and other essential loads must remain supplied during transitions and faults.
7. **Sub-hourly behavior:** Hourly energy balance cannot prove stability during fast load steps, motor starts, faults, or switching events.
8. **Lifecycle economics:** Capital cost, financing, tariffs, demand charges, fuel, staffing, service contracts, component replacement, insurance, taxes, and decommissioning.

The current generator simulator does not yet represent generator trips, fuel-delivery interruptions, minimum stable output, ramp limits, maintenance, or detailed controls. A capped generator case is useful, but it is not a reliability study.

## 5. The hard AI and hardware gaps

The AI work needs its own proof plan and must not borrow credibility from the energy models.

- Compare against a named, reproducible baseline on the same hardware, software versions, model, prompts, and workload.
- Report quality and task success alongside tokens per second, memory, energy use, and cost. Faster wrong answers are not an improvement.
- Measure joules and total cost per successfully completed task, not only tokens per second.
- Test multiple accelerator vendors and include engineering effort, software support, availability, and replacement costs.
- Test retrieval separately from stream processing. A long input being processed does not mean facts remain retrievable.
- Test safety with a pre-registered evaluation set, clear scoring, negative results, independent review, and regression checks.
- Do not claim general model-training improvements from small-model or narrow-dataset results.

## 6. The first real pilot should be deliberately small

Do not begin by promising a fully off-grid, self-sufficient AI campus. Start with an existing facility willing to share data and permit a limited, reversible project.

The pilot should:
- Keep the existing utility and safety systems in place unless an approved engineering design says otherwise.
- Identify a clearly bounded load or facility zone.
- Record a baseline for energy, peak demand, cooling, uptime, operating cost, and maintenance.
- Inspect existing electrical, cooling, UPS, generator, and building assets before deciding what can be reused.
- Compare at least a conventional utility-connected retrofit with a more independent configuration.
- Define test limits, rollback steps, responsible operators, and acceptance criteria before installation.
- Have qualified engineers and the authority having jurisdiction review the design.

A pilot is successful only if it meets pre-agreed safety, availability, energy, cost, and schedule targets. A model result alone is not a pilot result.

## 7. Go/no-go gates

| Gate | Required evidence | Decision |
|---|---|---|
| 0 — Scope | One target facility type, defined load, explicit operating goal, and clear boundaries. | Stop expanding the design until the scope is stable. |
| 1 — Data | Authorized interval data, site survey, equipment inventory, and utility information. | No site sizing without these inputs. |
| 2 — Feasibility | Hourly and failure-case analysis, equipment options, footprint, cost range, and sensitivities. | Reject options that cannot meet load, safety, or cost requirements. |
| 3 — Independent review | Qualified electrical, mechanical, structural, fire, controls, and utility review. | No construction based only on repository tools. |
| 4 — Pilot commitment | Site owner, permits path, vendor quotes, funding, installation plan, and acceptance tests. | No claims of deployment before this exists. |
| 5 — Demonstration | Witnessed results, operating logs, cost records, incident records, and independent review. | Only claim what the measured results support. |
| 6 — Repeatability | A second site or a repeatable package with documented variation and delivery costs. | Only then consider scaling the business model. |

## 8. Commercial test

The project must compare alternatives on the same basis:

- Existing facility with no retrofit.
- Conventional brownfield efficiency and power upgrade.
- Hybrid on-site generation and storage with grid connection.
- Island-capable system for a defined load and duration.
- More ambitious grid-independent system, including fuel and replacement dependencies.
- New-build facility as a schedule, cost, and footprint comparison.

For each option, report:
- Initial capital cost and financing assumptions.
- Annual electricity, fuel, cooling, maintenance, staffing, and insurance cost.
- Cost per available IT kW and cost per delivered compute workload.
- Expected downtime and backup requirements.
- Land and building footprint.
- Equipment lead times and construction schedule.
- Sensitivity to energy prices, utilization, hardware life, and financing.

Do not call a system cheaper until it is cheaper on a like-for-like lifecycle basis. Do not call it self-sustaining if it relies on unreported fuel, replacement parts, water, or outside maintenance.

## 9. Work priorities

### Priority 1 — Secure a real data source
Find a willing facility owner or operator. Request interval load data, one-line diagrams, equipment lists, utility bills/tariffs, outage history, and site constraints under an appropriate confidentiality agreement.

### Priority 2 — Improve the energy model against real operation
Add generator outages and fuel limits, generator ramp and minimum-load behavior, battery degradation and temperature assumptions, reserve rules, and explicit failure scenarios. Validate outputs against known operating data before using them for sizing.

### Priority 3 — Build a vendor-neutral compute comparison
Choose one representative AI workload and one baseline. Run it on at least two hardware platforms, including a refurbished option if available. Measure task quality, throughput, energy, memory, setup effort, and total cost.

### Priority 4 — Build the complete cost model
Include the building, power plant, cooling, grid charges, fuel, hardware, labor, maintenance, financing, and replacement cycles. Show assumptions and ranges rather than a single optimistic number.

### Priority 5 — Get outside review
Ask independent data-center, microgrid, electrical-safety, and AI systems specialists to challenge the assumptions. Record disagreements and change the design where evidence requires it.

## 10. Public description that is accurate today

> We are developing a modular brownfield data-center retrofit approach that combines reuse of suitable existing infrastructure, more flexible computing hardware, and staged on-site energy systems. The goal is to reduce the cost and time required to deploy reliable AI computing while improving energy resilience. The project currently includes planning documents and screening software; it has not yet been validated at an operating facility. Our next milestone is a data-backed feasibility study and a safely reviewed pilot.

This is a serious ambition, but it remains a hypothesis until a real facility proves the performance and economics. The project's credibility will come from transparent measurements, including results that do not meet the target.
