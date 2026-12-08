# Self-Sustaining Energy

Self-Sustaining Energy is a site-adaptable framework for assessing, sizing, specifying, building, and verifying data-center energy systems.

The repository organizes the engineering workflow from initial site assessment through load definition, technology selection, system sizing, implementation planning, and verification. Its project guide provides the scope, document map, and recommended sequence.

## Engineering workflow

- Establish facility loads and operating requirements.
- Assess site conditions and available energy resources.
- Develop system architecture and sizing assumptions.
- Document equipment specifications and integration requirements.
- Define construction, commissioning, and performance-verification activities.

Project-specific decisions are developed from verified site data, vendor documentation, and qualified engineering review.

Start with the [project guide](./README-PROJECT.md).

## Integration with the AI Reliability & Operations Framework

**System role:** Facility energy engineering data.

Provides site assessment, load definitions, energy-system sizing, equipment specifications, implementation planning, and verification references.

**Connection contract:** A validated data-source adapter exposes approved project inputs, units, source revisions, and engineering assumptions to the coordinator.

The central integration guide and module inventory are maintained in the [AI Reliability & Operations Framework](https://github.com/Slangy0-AFK/AI-Reliability-Operations-Framework). Each repository retains its own source, version history, and release process.

**Runtime handoff:** The coordinator consumes approved, versioned engineering inputs through a data-source adapter that preserves units, assumptions, document revisions, and review status.
