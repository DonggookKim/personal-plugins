# Evidence and state

## Evidence is claim-specific

| Claim | Preferred evidence | Insufficient alone |
|---|---|---|
| Intended outcome / priority | Explicit user decision, accepted issue criteria, approved decision record | Recent agent suggestion, inferred label |
| Implementation | Relevant code/diff at identified ref, linked commit | Issue closed, PR title |
| Integration | Merge metadata and target ref / ancestry or equivalent integration evidence | Local commit, open PR |
| Review | Review state and unresolved findings for relevant head | Approval for an older SHA |
| Verification | Actual test command/result or CI checks scoped to revision and criteria | Test file exists, generic green badge |
| Deployment / operation | Deployment revision plus relevant runtime verification when required | Merged main, configured deployment workflow |
| Deferred work | Explicit decision and resume condition | Silence or old open issue |

A user decision can determine scope or waive a requirement; it cannot prove a test was executed. An accepted waiver is not a pass. A recent source does not automatically override an authoritative source. For conflicts, describe both, compare dates and scope, identify what can actually be established, and request a decision only if needed.

Use concise evidence links (issue, PR, comment, commit permalink, check/run, deployment or accessible document). For unavailable links, name the source and its limitations; do not invent references. Distinguish direct observation, reported evidence, inference and unknown. A PR description is a report, not independent test execution. Never expose secrets or private conversation material.

## Conversation evidence

Apply [session-scope.md](session-scope.md) independently of repository retrieval. A session's creation time is not its activity time; substantive assistant result delivery can be relevant even on a day without a new user message. Treat task results as reported evidence until corroborated, and distinguish explicit acknowledgement, prior reporting, approval and verification. Never infer unread status from silence or claim complete session enumeration from a partial search.

## Efficient retrieval

1. Resolve the actual remote default/target branch and SHA. Use current branch only for explicitly local scope. In a local environment, examples of read-only inspection: git status --short, git log -n 10, git remote -v (do not print embedded credentials), git ls-remote <remote> refs/heads/<branch>. Remote availability and authentication vary. Do not fetch/checkout/reset to answer status.
2. Obtain relevant issues/PRs and recent transitions. Prefer linked work, active milestones, accepted requirements and known blockers; include older deferred work when it materially affects the goal. If result counts/pages are incomplete, say so and continue targeted pagination where needed.
3. Inspect selected PR metadata/diff and unresolved reviews; resolve check results for the actual revision (head vs merge SHA), including failed, pending, skipped, missing and stale checks. Check deployment evidence only for features where operation is relevant.
4. For local changes, inspect only when accessible and in scope. Never infer a clean tree remotely or attribute uncommitted changes to an agent.
5. If branch/PR head changes materially during retrieval, refresh affected evidence once or label the report mixed-time and qualify conclusions. No continuous polling.

GitHub CLI read examples (optional, adapt to available interfaces): gh repo view, gh issue list --state all, gh issue view <number> --comments, gh pr list --state all, gh pr view <number>, gh pr checks <number>. Respect limits and paginate as needed; do not treat default list size as the full inventory. Connected GitHub tools can supply equivalent evidence; do not require shell access.

## State model

Maintain distinct axes for each relevant item, then choose a summary status:

| Axis | Values (illustrative) |
|---|---|
| Scope | confirmed / proposed / superseded / unknown |
| Implementation | present / partial / absent (verified) / unknown |
| Integration | target-integrated / open PR / local-only / unknown / not applicable |
| Review | current approval / changes requested / pending / stale / unknown / not applicable |
| Validation | passed within named scope / failed / pending / skipped / not run (known) / unknown / not applicable |
| Operation | verified at revision / deployed-only / failed / pending / unknown / not applicable |

Use "not started" only with supporting evidence (for example explicit current decision); absence of a PR is not proof. "Awaiting verification" is appropriate when implementation exists but a required check has not been established. "Blocked" needs a concrete unmet prerequisite. "Deferred/excluded" needs a confirmed decision or must be qualified as proposed. "Complete" requires evidence for applicable acceptance criteria or explicit recorded waivers, with waivers stated. A completed subtask does not imply the feature/milestone is complete. Do not use percentages from issue counts unless requested and explain denominator.

## Delta

Prefer the user's last report, explicitly specified ref/time or a saved existing snapshot. Compare the same scope and record both timestamps/refs. A commit range supports code delta, not historical issue state; review/issue history or a prior snapshot is needed for status delta. If only part is reconstructible, report that part and label other changes unknown. If no baseline exists, report current state. Do not create snapshot files without request.

## Dependencies

Treat explicit accepted dependencies as confirmed; inferred dependencies are hypotheses. Follow enough linked items to classify readiness. A missing upstream API, data, approval or environment can block downstream work; identify its owner/decision if known. Flag cycles or contradictory prerequisites rather than inventing an order. Show independent tasks separately, preserving user priorities. Distinguish "next verification" from "next implementation."
