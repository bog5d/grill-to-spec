- **DMYZ V4.2 / model capability preservation and AIR handoff (2026-12-01 candidate)**: candidate in PR linked to Issue #14. Clarifies deterministic-rule scope, optional modules, baseline comparison and stop decisions. Not effective on main until independently reviewed and merged. See [policy](docs/MODEL_CAPABILITY_PRESERVATION.md), [ledger](docs/ISSUE-14-RECONCILIATION.md) and [DMYZ](DMYZ.md).
# SCP engineering policy versions

- **v3.8 delivery supplement (2026-11-29)**: Owner-approved risk-tiered delivery closure, authorization inheritance, post-merge verification and safety boundaries. See `docs/DELIVERY_CLOSURE.md`. This is a policy change; runtime implementation and unattended delivery require separate real-world verification.
- **v3.8 (2026-10-14)**: goal/outcome alignment first; dual progress measures; outcome-based Gate, incident response, mandatory v3.8 L1/L2 contract and negative regression for heartbeat-with-zero-work. v3.7 remains immutable historical reference.

- v3.7 candidate: Harness-native GCCSEG, evidence integrity, autonomy acceptance levels, L0/L1/L2 complexity classification.
- v3.6: previous user-authored principle set; v3.7 retains reuse scan, Kernel/Pack/Extension, role separation, capability growth, safety, and durable handoff.
- v3.4: historical SCP-v3.4.md retained for traceability.

The default branch is the published entry after review. Production consumers should pin a commit SHA or tag for repeatability. This repository's CI checks structural fixtures only; downstream projects must integrate the gate themselves. A passing structural gate does not establish semantic correctness or unattended execution.

- **SCP v3.8 / 目标不变量与能力继承 V1.0 (2026-12-07 candidate)**: new P0 incident and backward-compatible companion gate; independent review and merge required, downstream real execution proof separate. See `docs/GOAL_INVARIANT_INHERITANCE.md` and `docs/INCIDENT-20261207-ARCHITECTURE-GOAL-DRIFT.md`.


- SCP v3.8 / 六层目标锁定 V1.0 candidate: additive companion check, twelve-section contract and regression tests; independent review, merge and downstream proof required.
