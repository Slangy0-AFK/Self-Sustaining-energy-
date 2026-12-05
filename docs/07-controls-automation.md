# Controls and Automation

## Purpose and ownership

Define monitoring, supervisory dispatch, operator interfaces, and failure behavior for the integrated energy system. Electrical protection and switching design belongs in Document 03; equipment requirements belong in Document 08; cybersecurity requirements must be coordinated with the facility’s existing policies.

## Define control requirements

For each operating mode, specify inputs, outputs, authority, priorities, limits, fallback behavior, alarms, manual override, and operator action. Cover grid-connected operation, import/export limits, renewable curtailment, storage charge/discharge and reserve, island transition/recovery when applicable, cooling coordination, and emergency shutdown. Keep protective functions independent and fail-safe as required by the approved design.

Create an interface list for utility meters, generation, storage/BMS/PCS, facility loads, cooling, and site supervisory systems. Define time synchronization, units, quality flags, retention, access roles, communications-loss behavior, and event/audit logging. Apply least privilege, segmentation, secure remote access, backup/recovery, change control, and facility cyber review.

## Modeling and workbook workflow

Use the supplied sizing workbook as a screening aid, not as the control specification. Its suggested review sequence is `Load`, `Electrical`, `Cooling`, `PV_BESS`, `Microgrid`, `Fuel_Carbon`, then `Checks`. Blue cells are editable assumptions; yellow cells indicate open/placeholder items. Review assumptions and formulas with the responsible engineer; resolve failed checks rather than treating a populated output as validated.

The workbook’s 8,760-hour dispatch is based on synthetic solar data. Replace it with quality-controlled site-specific hourly generation and load series, aligned by time zone, before using dispatch results. This analysis does not implement, certify, or prove an actual EMS strategy.

## Outputs and verification

Issue control narratives/sequences, point and interface lists, alarm matrix, cybersecurity/interface requirements, and mode/fallback definitions. Document 12 owns functional testing; tests should exercise normal, abnormal, loss-of-communications, transition, recovery, and manual conditions required by the approved design.
