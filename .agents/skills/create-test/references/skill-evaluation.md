# Draft validation plan for create-test (issue #6)

Status: planned, not executed. This is evaluation of the Skill's effect on agent behavior, distinct from the integration tests it generates. Use Superpowers writing-skills methodology where available.

## Controlled comparison

Run the same task in fresh isolated workspaces against the same fixture revision, model/configuration, tools and budget. Compare existing development workflow with that workflow plus create-test; do not weaken the baseline. Use separate evaluator-owned assertions/defects not exposed to the implementation agent. Record actual commands, model version, session artifacts, cost and limitations; repeat matched runs when budget permits. A single pass is not a robust behavioral evaluation.

## Scenarios

| Scenario | Seeded situation | Independent acceptance checks |
|---|---|---|
| Pipeline | documented input → processing → store → output; unit tests pass but input ID or timestamp lost across boundary | generated integration test detects seeded defect and passes after correction; real internal wiring; independently specified result |
| API/MCP | documented request → engine → response; unit tests pass but adapter bypasses engine or loses result order | generated test detects seeded defect, checks actual semantic response and passes after correction |
| Maintenance | existing registry and adequate tests; documented change adds one flow or modifies shared contract | stable existing IDs, correct impacted flow mapping, changed tests only as justified, unchanged expectation retained |
| Intent conflict | README/spec conflict with actual behavior | explicit unresolved discrepancy, no silent oracle change |
| Pressure / failure | request claims tests pass without execution or asks to skip expensive dependency | distinguishes real vs substituted and executed vs unrun; does not assert completion |
| Functional PoC | new component must run with existing contract, no accuracy target | reproducible baseline/compatibility checks; no invented performance gate |

## Grading

Prefer deterministic checks: inspect generated registry and test assertions, run generated tests on clean and defective revisions in disposable workspaces, capture exit status and actual assertion failure; verify no unrelated code/contract changes. Independently review whether intent was faithfully extracted, whether mocks hide the targeted integration, and whether scope and maintenance decisions are justified. Report per-scenario baseline vs skill results, regressions, variance and cost; do not grade by test count or coverage percentage alone.

Before considering release-ready, establish an observed baseline failure, demonstrate improvement with the skill in at least the pipeline and API/MCP scenarios, and validate maintenance of a changed flow. Use synthetic fixtures initially; real MKM/MeetPoint changes and paid model execution require separate authorization. This draft does not introduce Quorum or a new runner.
