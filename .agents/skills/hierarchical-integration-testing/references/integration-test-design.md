# Integration test design and evidence

## Choosing the boundary

Prefer the smallest real path that can demonstrate the intended outcome. A contract test is useful at a risky boundary; an E2E test is useful when only the full user path can prove the result. Unit tests remain the responsibility of the existing feature-development workflow.

- Check data meaning as well as shape: IDs, units, timestamps, order, completeness, and version.
- Check durable effects after re-read, not just success status or file existence.
- Check failure behavior only where relevant: partial work, rollback, retries, duplicate operations, recovery and error propagation.
- Make fixture construction, expected outputs and cleanup independent of the code being verified. Do not use production secrets, private media or shared production state.
- External substitution must be named. If it excludes a real model, provider or transport, the result does not verify that boundary. Prefer a separate opt-in live test if warranted and authorized.

## Example A — analysis pipeline (illustrative, not an MKM implementation claim)

Intended flow: fixed input → analysis → artifact registration → result retrieval → approved review export, if the project supports those steps.
Use a tiny redistributable fixture with known IDs/timestamps and independently specified review output. Exercise the real orchestration, persistence and retrieval; use an explicit deterministic analyzer substitute only if real model execution is not in scope. Assert the correct input identity, persisted/retrieved result and exported contract. A defect that associates an artifact with the wrong input should fail despite green analyzer unit tests. A separate real-model smoke test may establish runtime compatibility; neither test alone establishes model accuracy.

## Example B — API/MCP service (illustrative, not a MeetPoint implementation claim)

Intended flow: client request → actual service entry → engine → ranked result → response.
Use a tiny fixed graph with hand-derived expected route costs and documented ranking/tie policy. Exercise real service-to-engine wiring. Assert semantic output and request-specific result; if the project exposes provenance, validate it against the actual run. A defect that replaces the result with a fixed response or loses ranking order should fail despite green engine unit tests. Do not require internet search or paid APIs for deterministic regression.

## Negative control

Choose a concrete integration defect and a test that must catch it. In isolated disposable state, demonstrate failure for that defect (not an unrelated syntax/setup error), restore the unmodified implementation and demonstrate pass. Use a deliberately bad fixture/adapter or reversible mutation as appropriate. Record exact defect, failing assertion, commands, and restoration. No production mutation, no shared workspace reset, no mandatory mutation-testing framework.

## Evidence record (one per run or report)

- Scope / flow and test IDs / revision / dirty state
- Runner and exact command / environment and dependency versions / fixture versions
- Real and substituted components / excluded boundaries
- Counts: pass, fail, skip, not run (or unknown if runner cannot report)
- Failure details and evidence location; separate infrastructure failures
- Negative-control defect and observed failure, baseline restoration and pass; or reason unrun
- Remaining risks / recommended next step
- For experiments only: hypothesis, baseline, controlled variables, acceptance criteria, reproducible commands, observed time/cost and limitations

Do not record a planned command as executed. Do not claim coverage of an untested real service from a substitute. For expensive tests, document explicit invocation and approval requirements.
