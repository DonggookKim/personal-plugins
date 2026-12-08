---
name: hierarchical-integration-testing
description: Use when building or extending a bottom-up test hierarchy to fill gaps between unit-tested behaviors, or when designing top-down integration and end-to-end tests from an agreed user perspective. Also use for system test audits and reproducible system-level experiments.
---

# Hierarchical Integration Testing

Maintain one reusable test suite with two complementary discovery modes: **Hierarchy Test (bottom-up)** for structural coverage and **Integration Test (top-down)** for confirmed user intent. Hierarchy coverage is the structural foundation; reaching a full system path does not by itself establish user acceptance.

## Scope and boundaries

- Reuse the repository's test runner, fixtures, CI policy, and established conventions. Do not introduce a framework or reorganize tests without a concrete need.
- When available, use Superpowers `test-driven-development` for feature-level RED/GREEN/REFACTOR, `writing-plans` for implementation planning, and `verification-before-completion` for fresh evidence. This skill complements those skills; it does not replace or require them. Unit tests are not the primary deliverable.
- Work in the authorized scope: audit/planning requests do not authorize edits. Test implementation does not authorize unrelated production fixes, contract changes, deployment, paid calls, or destructive operations.

## 0. Select mode and confirm authorization

Ask which mode the requester wants: **Hierarchy Test (bottom-up)** or **Integration Test (top-down)**. Accept both when explicitly requested. Do not repeat choices already supplied. Separate audit/planning from implementation authorization. Inspect and propose grounded options while decisions are pending.

- **Hierarchy Test:** Confirm target scope, `max_depth` (maximum exploration depth) and `auto_depth` (maximum depth without routine checkpoints), with 0 <= auto_depth <= max_depth. An explicitly bounded "all reachable" max depth is allowed. Propose a project-specific auto_depth (e.g. 1–2 for a first run), not a universal threshold. An agreed terminal boundary also caps exploration. Explain candidate costs and clarify conflicting constraints before starting. Users may adjust either depth at checkpoints.
- **Integration Test:** Front-load collaboration: agree on the actual user/consumer, goals, entry point, preconditions, permissions, normal and failure journeys, observable acceptance criteria and exclusions. After agreement, automatically design, generate and execute eligible tests without routine implementation questions. Return to dialogue for material new intent conflicts or scope changes only.

## Hierarchy Test workflow (bottom-up)

Read [hierarchy model](references/hierarchy-model.md) and [verification obligations](references/verification-obligations.md).

1. Extract L0 test knowledge: behavior, input/output, pre/postconditions, assertions, fixture, mock/substitute, exceptions and evidence. Multiple tests of one behavior are evidence, not separate execution steps. Record missing unit evidence; do not treat it as covered. Identify mocked internal boundaries as candidate gaps; verify against actual existing integration tests.
2. Trace real call, data and state dependencies. Build a logical coverage DAG of bounded connected scenarios. L1 is a direct handoff; higher levels extend connected execution positions, including fan-in/fan-out and bounded cycles. Use the depth rules in the hierarchy reference; never derive adjacency from file order. Enumerate feasible candidate ranges without requiring a test at every intermediate level.
3. For each range, derive explicit integration verification obligations and feasible interaction scenarios. Distinguish structural depth from interaction strength (number of input/state factors jointly considered). Select interaction strength based on risk, evidence and cost; use constrained pairwise or higher-order combinations where justified, not exhaustive Cartesian products by default. Inspect actual assertions, setup and real/substituted boundaries. Reuse adequate coverage; create or strengthen tests only for distinct uncovered obligations. Keep infeasible, duplicate, unresolved, blocked and budget-deferred candidates separate.
4. Before entering each depth above auto_depth, present prior-layer evidence and the next-layer plan (scope, obligations, ambiguities, risks, cost and deferred candidates); wait for user approval or revised depth/scope before implementing that layer. At or below auto_depth, proceed automatically for clear contracts. At ANY depth, ask about material intent ambiguity, conflicting contracts, major subsystem/user-intent boundaries or unsafe/unauthorized work when a decision is required. Batch questions, continue independent authorized work and never invent an oracle. Record unresolved obligations and do not advance dependent tests without resolution. Reuse confirmed top-down intent; if absent, apply its user-definition dialogue only where necessary.
5. Apply the shared harness and execution guidance. Each test independently runs the real composition with its own setup/cleanup; never call child test functions to implement a parent. Record child IDs as logical coverage, not runtime dependencies. If an upper-layer defect exposes a lower-layer gap, add a focused regression within authorization and recheck affected parents; never weaken expectations to pass.
6. Stop at the authorized maximum depth/boundary, no further feasible candidates, or an explicit checkpoint/budget block. Report layer-by-layer analyzed, reused, created, unresolved, blocked and deferred obligations and actual run evidence. Record checkpoint decisions and reviewed revision in the report or existing authorized coverage record. Revalidate impacted layers after changes. A dedicated persistent manifest is optional; do not assume one exists or force a new schema.

## Integration Test workflow (top-down)

### 1. Agree user definition before implementation

Read README (including Quick Start and examples), AGENTS.md, specifications, architecture, API/data contracts, relevant accepted issues/PRs, and existing test/CI configuration. Locate an existing user-flow registry or test plan. Record source paths/sections and the revision inspected.

Derive **intended flows** from documented goals for the confirmed perspective. Capture the actor, role, entry point, permissions, preconditions, sequence, observable outcomes and persisted effects. Use the actor’s actual UI, CLI, API/MCP or pipeline entry point for acceptance. Internal assertions can help diagnose failures, while acceptance checks prove what the confirmed actor can observe. Distinguish documented/approved behavior from inferred or unresolved intent. README is a starting point, not an infallible source of truth. Where authoritative sources conflict or intent is missing, report the conflict; do not silently make current implementation the oracle.

Trace **implemented flows**: real entry points, components, adapters, data transformations, state changes, persistence, external dependencies, and failure paths. Compare intent to implementation and existing tests. Record discrepancies independently of whether tests pass.

Present grounded candidate scenarios and explicit acceptance criteria to the requester. Use a dialogue loop: propose, ask about material ambiguity or missing intent, incorporate the answer, and confirm the resulting scope and criteria. Cover relevant normal, failure, recovery and permission behavior; do not ask about irrelevant cases or low-level implementation choices. A clear request or already approved registry can satisfy confirmation without redundant questions. Do not implement an unconfirmed acceptance criterion. Once agreed, derive verification obligations from the accepted criteria, map coverage, and generate and execute tests automatically within authorization. Finish by reporting acceptance evidence and remaining gaps; do not require routine approval of each generated test. Return to dialogue only for newly discovered material intent conflicts or scope changes; continue independent confirmed work.

### 2. Maintain the user-flow registry

Reuse an existing equivalent document; otherwise establish a version-controlled registry (default suggestion: `docs/testing/user-flows.md`). Use [the registry reference](references/user-flow-registry.md). In audit-only mode propose changes instead of writing files.

Give flows stable IDs. For each flow record intent evidence, confirmation status, entry point, boundaries, expected observable outcomes, risk, and links to actual test IDs/paths. Include known gaps, blocked dependencies, and deliberate exclusions. Keep detailed API specifications at their existing source; link rather than duplicate.

On subsequent invocations:
- Read the registry and the current requirements/diff against the last reviewed revision. Check affected flows and shared dependencies, including configuration, schema, storage and deployment changes.
- Add newly intended flows; revise only legitimately changed expectations; preserve unchanged acceptance criteria. Mark retired flows with the source of the approved retirement.
- Update registry and test mapping together. Recheck unresolved intent and stale mappings. A code refactor alone must not redefine a user's expected result.
- If no usable revision/diff is available, re-audit relevant flows; do not claim complete change-impact coverage.

The registry is durable intent and coverage mapping, not a log of transient PASS results.

### 3. Select tests by user impact and missing coverage

Start with critical documented happy paths. Add targeted integration checks at boundaries where failures could be hidden by a full-path result. Cover meaningful negative/recovery scenarios when relevant: invalid input, dependency failure, timeout, partial writes, retries, duplicate work, state transitions, concurrency or compatibility. Do not require every category for every project.

Map existing tests (including Hierarchy Tests) to each flow by reading actual assertions, fixtures, entry points and mocked boundaries, not by filename or test count. Reuse an existing test only if its execution scope, actor context, observable assertions and relevant real boundaries satisfy the agreed acceptance criterion. If the scope matches but assertions are insufficient, strengthen the test when appropriate; otherwise add a focused or full-path case. Record both hierarchy coverage and user-flow IDs against shared test IDs instead of duplicating equivalent tests. A complete structural path does not automatically cover permissions, alternate scenarios or actor-specific outcomes. Do not force a hierarchy-only invocation to create or confirm user flows. Prioritize high-impact untested paths; explain any deferred ones.

Use [verification obligations](references/verification-obligations.md) for the shared mapping and coverage rules. Design each case with the entry point, controlled initial state, representative fixture, real components, independently derived expected outcome, specific failure to detect, cleanup and execution command. Choose the smallest scope that proves the intended behavior; reserve E2E for outcomes that require the whole route. See [integration-test design and evidence](references/integration-test-design.md).

## 4. Build and validate the harness

Use real internal components and their production wiring where practical. Isolate test storage and credentials. Mock or substitute only explicitly justified boundaries (e.g. paid, unstable or destructive external services); list the excluded behavior. A stubbed boundary is not evidence of live service compatibility. Prefer a small representative fixture, deterministic seed and pinned relevant data/model versions.

Assert observable results: semantic values, identity/time/order preservation, persisted state after re-read, output contract, and error/recovery behavior. Do not calculate expected values by copying or calling the implementation under test. For nondeterministic results, use justified invariants or tolerances rather than invented thresholds.

Prioritize boundary-focused negative controls or mutations for important new obligations (wrong ID, dropped fields, reordered events, swallowed exceptions, duplicate writes). Prove that a new test detects its intended defect. For a missing/fixed behavior, demonstrate the expected failure and subsequent pass when available. For an already-working flow, use an isolated negative control or reversible defect injection when safe. Run against a disposable workspace or fixture; never modify a user's working changes, production or shared data to inject faults. Restore the baseline and confirm the normal run passes. If the check cannot safely be performed, report that test effectiveness remains unverified. Do not change a correct expectation to make a failing implementation pass.

## 5. Execute and maintain

Run the affected component connection or integration/E2E tests with the project's normal commands, plus relevant existing regression suites according to scope and policy. Report exact commands, revision, environment/fixture versions, counts, failures, skips, unrun cases and reasons, and links/paths to evidence. Distinguish test failure from infrastructure failure. Do not claim an unexecuted or simulated path passed.

For a new feature, changed contract, refactor, regression or release, repeat impact analysis and update affected tests and applicable coverage records/registry in the same change when authorized. Reuse valid hierarchy coverage across runs; re-audit stale mappings and do not imply a separate manifest exists. For CI, prefer the existing fast deterministic suite; document opt-in commands for GPU, browser, live-network or expensive cases. Never enable paid/external CI without approval.

## Optional: system-level experiments

When evaluating a new technology or PoC, define a falsifiable hypothesis, baseline, controlled variables, fixture/data/model versions, execution commands, acceptance criteria, and time/cost observations. Separate successful execution and contract compatibility from performance/accuracy improvement. Do not require invented performance targets for a functional PoC or present external benchmark results as local measurements.

## Completion output

Report the selected mode(s), confirmed scope, and max_depth, auto_depth, stopping boundary, checkpoint decisions and layer-by-layer coverage DAG summary for Hierarchy Test or the confirmed actor, entry point, observable acceptance criteria and affected user-flow IDs for Integration Test. Identify shared tests, obligation/interaction coverage, distinct remaining gaps and unconfirmed criteria where applicable. Report counts against an explicit inventory; never invent a coverage denominator. Include intent conflicts and test gaps, files changed and mapped test IDs, real and substituted boundaries, execution and negative-control evidence, and unresolved P0/P1 risks and next actions. State whether this was an audit, plan, implementation or verification. Keep unconfirmed requirements and untested paths explicit.
