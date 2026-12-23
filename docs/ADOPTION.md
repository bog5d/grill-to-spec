# Adopt SCP v3.8

1. Classify the change L0 (small), L1 (engineering), or L2 (autonomous) using HARNESS.md.
2. For L1/L2, read README.md, START_HERE.md, SCP-v3.8.md, HARNESS.md and the local project contract. Freeze the user-visible north-star, baseline, hard gates and outcome evidence before implementing.
3. Declare GCCSEG in a versioned JSON artifact; validate using `python scripts/check_gccseg.py --require-v3-8 path/to/task.json`.
4. Record engineering completion and *outcome attainment* separately; a heartbeat-only test cannot prove unattended work. Record real evidence, not model claims; independently review semantic claims and actual execution.
5. Add the checker and regression tests to each project's own CI. This repository cannot automatically block merges elsewhere.
6. For L2, prove CLI, real execution, autonomous dispatch, failover, and unattended handoff separately.
7. Pin the rule version to a reviewed tag or commit, and upgrade through a controlled PR.

A plain URL in a prompt is a reference, not proof that an agent fetched or complied with it. If unavailable, report the missing rule source and do not claim compliance.

For asset integration, migration, upgrade or replacement, use [Goal invariant and capability inheritance V1.0](GOAL_INVARIANT_INHERITANCE.md). Protect the approved baseline and digest outside candidate control, wire the companion checker into the existing project Gate, and verify actual positive and bypass-negative execution independently. No automatic downstream adoption is implied.


For new L1/L2 adopt [Six-layer Goal Lock V1.0](GOAL_LOCK_V1.md) using the existing dispatcher and reviewer. Pin approved baseline and observations digests outside candidate control; prove actual positive and negative executions and protection of the caller, not just a policy link. Existing tasks shadow-only unless separately authorized.
