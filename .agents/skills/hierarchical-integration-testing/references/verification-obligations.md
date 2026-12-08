# Shared verification obligations

An obligation is a concrete, evidence-backed condition to prove under specified preconditions and real boundaries, not simply a component or executed line. Derive bottom-up obligations from contracts and composition; derive top-down obligations from confirmed actor acceptance criteria. Never assume current implementation is the intended oracle.

## Inventory

Consider contract/schema, semantic data propagation, state transitions, identity/time/order preservation, fan-in composition, error propagation, persistence/re-read, retries/recovery, idempotency, concurrency and compatibility as applicable. Include permissions and observable user outcomes where agreed. Do not force every category.

Record stable ID, scope/scenario/depth (if applicable), intent source and status, preconditions, expected result, defect to detect, real/substituted boundaries, risk, test IDs, execution evidence and remaining gaps. Example: O-01 at AB checks preserved input ID across the real handoff; O-02 at ABC checks the same ID survives persistence and retrieval. If existing tests already prove O-02, reuse them; running ABC alone is not proof.

## Interaction strength and candidate selection

Structural depth and t-way input/state interaction strength are independent. Identify feasible factor values/branches and constraints from actual contracts and code. Use risk-based representative cases, constrained pairwise combinations where useful, and higher-order combinations when a plausible failure requires them. Distinguish CLING-inspired caller/callee interaction coverage from formal combinatorial coverage; do not claim CBC or t-way completeness without actual instrumentation or a verified covering set. Record factors, constraints, selected cases and deferred combinations.

Filter in order: scope/boundary, feasibility (unknown is not infeasible), existing assertion coverage, equivalent obligations/scenarios and execution cost. Prioritize material gaps; never silently discard a reachable obligation for low risk or cost. Record deferred candidates and why. An upper-level test may share test IDs with lower layers or user flows only if its assertions, context, real boundaries and fixture satisfy each obligation.

## Coverage and evidence

Track node, edge, path, interaction, obligation and user-flow coverage as applicable. Separate observed execution from asserted behavior and test effectiveness. Record covered/partial/gap/blocked/unresolved/deferred, plus run pass/fail/skip/not-run separately. Report counts and percentages only with an explicit scoped denominator; use counts or unknown if no defensible inventory exists. Do not claim complete coverage of unbounded paths. Prioritize meaningful obligations rather than test counts or raw line coverage.

For new critical obligations, choose a targeted negative control (e.g. wrong ID, altered timestamp, omitted field, wrong ordering, swallowed error, duplicate write) in isolated disposable state. Verify that the intended assertion fails, restore and rerun baseline, or document why not executed. See [integration-test design](integration-test-design.md).
