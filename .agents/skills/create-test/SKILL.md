---
name: create-test
description: Use when building or extending a bottom-up test hierarchy to fill gaps between unit-tested behaviors, or when designing top-down integration and end-to-end tests from an agreed user perspective. Also use for system test audits and reproducible system-level experiments.
---

# Create Test

Maintain one reusable test suite with two complementary discovery modes: **Hierarchy Test (bottom-up)** for structural coverage and **Integration Test (top-down)** for confirmed user intent. Hierarchy coverage is the structural foundation; reaching a full system path does not by itself establish user acceptance.

## Scope and boundaries

- Reuse the repository's test runner, fixtures, CI policy, and established conventions. Do not introduce a framework or reorganize tests without a concrete need.
- When available, use Superpowers `test-driven-development` for feature-level RED/GREEN/REFACTOR, `writing-plans` for implementation planning, and `verification-before-completion` for fresh evidence. This skill complements those skills; it does not replace or require them. Unit tests are not the primary deliverable.
- Work in the authorized scope: audit/planning requests do not authorize edits. Test implementation does not authorize unrelated production fixes, contract changes, deployment, paid calls, or destructive operations.

## 0. Select mode and confirm authorization

Ask which mode the requester wants: **Hierarchy Test (bottom-up)** or **Integration Test (top-down)**. Accept both when explicitly requested. Do not repeat choices or inputs already supplied. Keep audit, planning and implementation authorization separate from mode selection. While inputs are pending, inspect the repository and propose grounded options.

- **Hierarchy Test:** Confirm target scope and maximum depth (a nonnegative integer, or explicitly all reachable depths within scope). Offer concrete stopping boundaries and explain the estimated candidate count if useful. Honor any explicit terminal boundary as an additional cap; clarify conflicting constraints before starting. Once scope and depth are agreed, automatically analyze, generate and run eligible tests through that depth without requesting per-layer or per-test approval, subject to execution authorization.
- **Integration Test:** Confirm whose perspective defines success: end user, operator, CLI caller, API/MCP client, downstream pipeline, or another actual consumer. Use iterative dialogue to agree on goals, entry points, preconditions, permissions, scenarios, observable success/failure outcomes and exclusions before implementing acceptance tests. Do not substitute inferred behavior for agreement. Reuse already confirmed intent unless it changed.

## Hierarchy Test workflow (bottom-up)

1. Establish L0 from existing unit tests and the behaviors/contracts they actually assert. Trace real execution, data and state dependencies; do not infer adjacency from file order or test names. Multiple tests of the same behavior are evidence for that behavior, not independent execution steps. Record missing unit-level evidence instead of silently treating it as covered.
2. Build a coverage graph from relevant production composition. L1 represents direct handoffs; subsequent levels extend connected lower-level ranges by one additional base behavior along a real execution path. For a linear path A → B → C → D, candidates are L0: A, B, C, D; L1: AB, BC, CD; L2: ABC, BCD; L3: ABCD. For n distinct positions on a linear path and maximum depth d (capped at n-1), the number of non-unit candidate ranges is d*n - d*(d+1)/2, not a required test count. For branches, joins and cycles, use feasible bounded execution scenarios, including joint-input interactions where relevant; count depth by distinct execution positions within the bounded scenario, not by arbitrary group size or test function count. Deduplicate equivalent candidates and avoid unbounded loop expansion.
3. Explore successive layers to the agreed maximum depth, even if an intermediate candidate needs no new test or is blocked. A candidate and a test implementation are distinct. For each candidate, inspect existing assertions, fixtures, real/substituted boundaries and relevant lower-level evidence. Generate a new test or strengthen an existing test only when a distinct composition-specific verification obligation is missing (data/state propagation, cross-boundary invariants, error handling, ordering, persistence, etc.). Record adequate existing coverage, explicit exclusions and reasons for deferring. Do not equate executed code with an asserted contract.
4. Keep a logical coverage DAG: a range may share lower-level ranges with multiple parents. Record depth, range/scenario, child coverage IDs, actual test IDs/paths (if any), asserted obligations, evidence and residual gaps. Child IDs describe logical coverage, not runtime test dependencies. Every actual test independently runs real composition with its own setup/cleanup; never implement a parent by calling child test functions.
5. Automatically apply shared harness and execution guidance below for eligible tests within the approved scope. If expected behavior is ambiguous or conflicting, mark that obligation unresolved, cite the conflict and continue independent candidates; do not invent an oracle or stop for routine approval. Respect safety, cost and permission constraints; report blocked work without claiming success. Do not modify production code merely to make generated tests pass.
6. Stop at the authorized depth/boundary or when no further feasible candidates exist. Report each layer's analyzed, reused, created, unresolved, blocked and deferred coverage; distinguish candidate depth from implemented coverage and actual execution results. Reassess affected layers when code or tests change. Reuse existing repository coverage records if available; a dedicated hierarchy manifest is not required by this skill.

## Integration Test workflow (top-down)

### 1. Discover intent before implementation

Read README (including Quick Start and examples), AGENTS.md, specifications, architecture, API/data contracts, relevant accepted issues/PRs, and existing test/CI configuration. Locate an existing user-flow registry or test plan. Record source paths/sections and the revision inspected.

Derive **intended flows** from documented goals for the confirmed perspective. Capture the actor, role, entry point, permissions, preconditions, sequence, observable outcomes and persisted effects. Use the actor’s actual UI, CLI, API/MCP or pipeline entry point for acceptance. Internal assertions can help diagnose failures, while acceptance checks prove what the confirmed actor can observe. Distinguish documented/approved behavior from inferred or unresolved intent. README is a starting point, not an infallible source of truth. Where authoritative sources conflict or intent is missing, report the conflict; do not silently make current implementation the oracle.

Trace **implemented flows**: real entry points, components, adapters, data transformations, state changes, persistence, external dependencies, and failure paths. Compare intent to implementation and existing tests. Record discrepancies independently of whether tests pass.

Present grounded candidate scenarios and explicit acceptance criteria to the requester. Use a dialogue loop: propose, ask about material ambiguity or missing intent, incorporate the answer, and confirm the resulting scope and criteria. Cover relevant normal, failure, recovery and permission behavior; do not ask about irrelevant cases or low-level implementation choices. A clear request or already approved registry can satisfy confirmation without redundant questions. Do not implement an unconfirmed acceptance criterion. Once agreed, generate and execute tests automatically within authorization. Return to dialogue only for newly discovered material intent conflicts or scope changes; continue independent confirmed work.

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

Design each case with the entry point, controlled initial state, representative fixture, real components, independently derived expected outcome, specific failure to detect, cleanup and execution command. Choose the smallest scope that proves the intended behavior; reserve E2E for outcomes that require the whole route. See [integration-test design and evidence](references/integration-test-design.md).

## 4. Build and validate the harness

Use real internal components and their production wiring where practical. Isolate test storage and credentials. Mock or substitute only explicitly justified boundaries (e.g. paid, unstable or destructive external services); list the excluded behavior. A stubbed boundary is not evidence of live service compatibility. Prefer a small representative fixture, deterministic seed and pinned relevant data/model versions.

Assert observable results: semantic values, identity/time/order preservation, persisted state after re-read, output contract, and error/recovery behavior. Do not calculate expected values by copying or calling the implementation under test. For nondeterministic results, use justified invariants or tolerances rather than invented thresholds.

Prove that a new test detects its intended defect. For a missing/fixed behavior, demonstrate the expected failure and subsequent pass when available. For an already-working flow, use an isolated negative control or reversible defect injection when safe. Run against a disposable workspace or fixture; never modify a user's working changes, production or shared data to inject faults. Restore the baseline and confirm the normal run passes. If the check cannot safely be performed, report that test effectiveness remains unverified. Do not change a correct expectation to make a failing implementation pass.

## 5. Execute and maintain

Run the affected component connection or integration/E2E tests with the project's normal commands, plus relevant existing regression suites according to scope and policy. Report exact commands, revision, environment/fixture versions, counts, failures, skips, unrun cases and reasons, and links/paths to evidence. Distinguish test failure from infrastructure failure. Do not claim an unexecuted or simulated path passed.

For a new feature, changed contract, refactor, regression or release, repeat impact analysis and update affected tests and applicable coverage records/registry in the same change when authorized. Reuse valid hierarchy coverage across runs; re-audit stale mappings and do not imply a separate manifest exists. For CI, prefer the existing fast deterministic suite; document opt-in commands for GPU, browser, live-network or expensive cases. Never enable paid/external CI without approval.

## Optional: system-level experiments

When evaluating a new technology or PoC, define a falsifiable hypothesis, baseline, controlled variables, fixture/data/model versions, execution commands, acceptance criteria, and time/cost observations. Separate successful execution and contract compatibility from performance/accuracy improvement. Do not require invented performance targets for a functional PoC or present external benchmark results as local measurements.

## Completion output

Report the selected mode(s), confirmed scope, and the depth, stopping boundary and layer-by-layer coverage DAG summary for Hierarchy Test or the confirmed actor, entry point, observable acceptance criteria and affected user-flow IDs for Integration Test. Identify shared tests, distinct remaining gaps and unconfirmed criteria where applicable. Include intent conflicts and test gaps, files changed and mapped test IDs, real and substituted boundaries, execution and negative-control evidence, and unresolved P0/P1 risks and next actions. State whether this was an audit, plan, implementation or verification. Keep unconfirmed requirements and untested paths explicit.
