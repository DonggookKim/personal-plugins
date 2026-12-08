# User-flow registry

Use existing project documentation and naming conventions first. If no equivalent exists, suggest `docs/testing/user-flows.md` as a tracked file. A registry maps intended behavior to executable verification and survives individual feature PRs. It is not a second source of API truth or a permanent assertion that tests pass.

## Suggested minimal format

```markdown
# User flows and integration coverage
Last reviewed revision: <git SHA or unknown>
Scope: <subsystems included/excluded>

## UF-001 — <user goal>
- Actor / entry point: <human, CLI, API, MCP, pipeline; command or route>
- Intent source: <README section / accepted spec / issue / contract; revision>
- Intent status: documented | approved | inferred | disputed
- Preconditions and fixture: <minimum meaningful input/state>
- Intended sequence: <entry → components → observable result>
- Boundaries / dependencies: <contracts, storage, external systems>
- Expected outcomes: <semantic output, persistent state, relevant invariants>
- Risk / priority: <P0/P1/P2 and reason>
- Verification obligation IDs / hierarchy coverage (if applicable): <IDs and evidence>
- Tests: <IT-001 path::test_name; E2E-001 path::test_name>
- Coverage: covered | partial | gap | blocked
- Remaining gaps / exclusions: <reason, next action>
```

Coverage means mapped test assertions and wiring, not current execution success. Keep recent execution evidence separately. Inferred/disputed expectations may be proposed for review, but may not silently replace approved behavior.

## Test matrix

| Test ID | Flow ID | Boundary or journey | Fixture / preconditions | Independent expected outcome | Real vs substituted | Priority | Test path / command | Gap |
|---|---|---|---|---|---|---|---|---|
| IT-001 | UF-001 | API → service → store | isolated store, fixed input | re-read equals independently specified record | real internal; no live calls | P0 | actual path and command | none / explicit |

Rows describe planned or existing tests; mark unimplemented entries as such. A flow may map to multiple tests, and a test may cover multiple flows with explicit assertions. Do not mistake many mapped tests for meaningful coverage.

## Maintenance rules

1. On first use, extract intended flows before tracing code. Link evidence; separate current implementation and unresolved contradictions.
2. On change, compare requirements and changed files/dependencies with the last reviewed revision, then identify impacted flow IDs. Include transitive effects at shared boundaries.
3. Keep IDs stable. Add a new ID for a genuinely new goal. Change expectations only with documented intent; retire obsolete flows with rationale and source. Preserve the previous expectations in Git history.
4. Reuse adequate test mappings, update stale paths, add missing assertions and regression tests. Keep registry and tests synchronized in the authorized change.
5. Record the reviewed revision and scope accurately. If a change only covers part of the system, do not imply full re-review. Do not overwrite other reviewers' evidence.
