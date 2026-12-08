---
name: create-test
description: Use when auditing or filling gaps between unit-tested components, or when establishing integration and end-to-end tests for an explicit user or consumer workflow. Also use to validate changes across boundaries or design reproducible system-level experiments.
---

# Create Test

Build and maintain tests for component connections and intended user workflows.

## Scope and boundaries

- Reuse the repository's test runner, fixtures, CI policy, and established conventions. Do not introduce a framework or reorganize tests without a concrete need.
- When available, use Superpowers `test-driven-development` for feature-level RED/GREEN/REFACTOR, `writing-plans` for implementation planning, and `verification-before-completion` for fresh evidence. This skill complements those skills; it does not replace or require them. Unit tests are not the primary deliverable.
- Work in the authorized scope: audit/planning requests do not authorize edits. Test implementation does not authorize unrelated production fixes, contract changes, deployment, paid calls, or destructive operations.

## 0. Confirm scope at the start

Ask which test scope the requester wants: **component connection** or **user-flow integration**. Accept both when explicitly requested and confirm the inputs for each. Confirm an explicit choice already supplied in the request without asking again. Keep audit, planning, and implementation authorization separate from test scope. While decisions are pending, inspect the repository and propose grounded options. Resolve missing scope inputs before designing concrete cases or writing tests.

- **Component connection**: Ask how far above the existing unit-tested behavior to go. Offer concrete stopping points from the project where possible. Depth 1 verifies a direct handoff, depth 2 verifies a composed chain of direct handoffs, and deeper levels need an agreed terminal boundary. Record the maximum depth and name its stopping boundary. If the requested depth and boundary conflict, clarify before proceeding.
- **User-flow integration**: Ask whose perspective defines success. A perspective can be an end user, operator, CLI caller, API/MCP client, or downstream pipeline. Confirm the actor and role, goal, entry point, relevant permissions or starting state, and outcome the actor can observe. Propose candidates grounded in README or contracts when the request is vague. For multiple actors or surfaces, confirm each in-scope perspective and define its acceptance criteria separately.

## Component connection workflow

1. Read the relevant unit tests and their assertions, fixtures and mocks. Trace production composition to identify which contracts each unit covers and which handoffs remain unverified. Include uncovered data, state and error propagation at real boundaries.
2. Map existing unit tests at depth 0, direct handoff checks at depth 1, then composed checks in successive layers. For each proposed check record its test ID or path, child coverage IDs, exercised boundaries, contract/assertion, and residual gaps. A composed check builds on the boundaries covered by lower layers. Keep every test independently runnable with its own setup. Reuse existing coverage and fixtures where suitable.
3. Add checks within the agreed depth only where composition introduces a distinct failure mode. Stop at the agreed boundary and report deeper gaps as deferred. Apply the shared harness and execution guidance in sections 4–5. Report the lower-to-higher coverage mapping instead of requiring a user-flow registry for a component-only request.

## User-flow integration workflow

### 1. Discover intent before implementation

Read README (including Quick Start and examples), AGENTS.md, specifications, architecture, API/data contracts, relevant accepted issues/PRs, and existing test/CI configuration. Locate an existing user-flow registry or test plan. Record source paths/sections and the revision inspected.

Derive **intended flows** from documented goals for the confirmed perspective. Capture the actor, role, entry point, permissions, preconditions, sequence, observable outcomes and persisted effects. Use the actor’s actual UI, CLI, API/MCP or pipeline entry point for acceptance. Internal assertions can help diagnose failures, while acceptance checks prove what the confirmed actor can observe. Distinguish documented/approved behavior from inferred or unresolved intent. README is a starting point, not an infallible source of truth. Where authoritative sources conflict or intent is missing, report the conflict; do not silently make current implementation the oracle.

Only then trace **implemented flows**: real entry points, components, adapters, data transformations, state changes, persistence, external dependencies, and failure paths. Compare intent to implementation and existing tests. Record discrepancies independently of whether tests pass.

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

Map existing tests to each flow by reading actual assertions, fixtures and mocked boundaries, not by filename or test count. Reuse adequate coverage. Prioritize high-impact untested paths; explain any deferred ones.

Design each case with the entry point, controlled initial state, representative fixture, real components, independently derived expected outcome, specific failure to detect, cleanup and execution command. Choose the smallest scope that proves the intended behavior; reserve E2E for outcomes that require the whole route. See [integration-test design and evidence](references/integration-test-design.md).

## 4. Build and validate the harness

Use real internal components and their production wiring where practical. Isolate test storage and credentials. Mock or substitute only explicitly justified boundaries (e.g. paid, unstable or destructive external services); list the excluded behavior. A stubbed boundary is not evidence of live service compatibility. Prefer a small representative fixture, deterministic seed and pinned relevant data/model versions.

Assert observable results: semantic values, identity/time/order preservation, persisted state after re-read, output contract, and error/recovery behavior. Do not calculate expected values by copying or calling the implementation under test. For nondeterministic results, use justified invariants or tolerances rather than invented thresholds.

Prove that a new test detects its intended defect. For a missing/fixed behavior, demonstrate the expected failure and subsequent pass when available. For an already-working flow, use an isolated negative control or reversible defect injection when safe. Run against a disposable workspace or fixture; never modify a user's working changes, production or shared data to inject faults. Restore the baseline and confirm the normal run passes. If the check cannot safely be performed, report that test effectiveness remains unverified. Do not change a correct expectation to make a failing implementation pass.

## 5. Execute and maintain

Run the affected component connection or integration/E2E tests with the project's normal commands, plus relevant existing regression suites according to scope and policy. Report exact commands, revision, environment/fixture versions, counts, failures, skips, unrun cases and reasons, and links/paths to evidence. Distinguish test failure from infrastructure failure. Do not claim an unexecuted or simulated path passed.

For a new feature, changed contract, refactor, regression or release, repeat the impact analysis and update tests plus registry in the same change when authorized. For CI, prefer the existing fast deterministic suite; document opt-in commands for GPU, browser, live-network or expensive cases. Never enable paid/external CI without approval.

## Optional: system-level experiments

When evaluating a new technology or PoC, define a falsifiable hypothesis, baseline, controlled variables, fixture/data/model versions, execution commands, acceptance criteria, and time/cost observations. Separate successful execution and contract compatibility from performance/accuracy improvement. Do not require invented performance targets for a functional PoC or present external benchmark results as local measurements.

## Completion output

Report the confirmed scope and either the depth, stopping boundary and coverage hierarchy or the actor, entry point, observable acceptance criteria and affected user-flow IDs. Include intent conflicts and test gaps, files changed and mapped test IDs, real and substituted boundaries, execution and negative-control evidence, and unresolved P0/P1 risks and next actions. State whether this was an audit, plan, implementation or verification. Keep unconfirmed requirements and untested paths explicit.
