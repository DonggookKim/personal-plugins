# Status report template

Use this as a checklist, not a fixed-length format. Match the user's language and scope; omit empty sections or say none found within scope. Keep the answer short enough to support a decision. Cite material claims inline using the available URLs or evidence locations.

## Current state

[Repository / workstream] — [target branch and SHA if known], [observed timestamp or date].
[Current milestone, actual supported capabilities, and most important remaining gap in 2–3 sentences.]

Chat scope (compact): [mode; last substantive work date and timezone; prior completed resume checkpoint if available; sessions discovered/reviewed if knowable; earlier results or dependencies included; coverage complete/partial/unknown/unavailable and reason]. Do not invent dates or counts. If expanded, state why. The repository scope is independent.

## Since last report
[Baseline date/ref/source; meaningful changes, decisions and regressions.] If no trustworthy baseline, say "Current snapshot; previous comparison point unavailable." Do not label inferred history as a delta.

Include newly delivered work results and changed pending tasks; distinguish confirmed user decisions from unacknowledged/unknown results. Avoid repeating unchanged already-reported results unless they remain actionable.

## Work inventory

| Workstream / capability | State and evidence | Remaining gap / dependency |
|---|---|---|
| [name, issue/PR links] | [implemented/integrated/reviewed/verified/deployed as applicable] | [specific missing acceptance criterion or next check] |

Group by goal. Show completed, active and actionable backlog separately from blocked, deferred and unknown items when useful. Include the confirmed priority if available; label recommendations separately. Do not invent precise counts or percent complete.

## Discrepancies / cleanup candidates

[Observed mismatch → evidence → suggested action, with reason and any confirmation needed.] Do not perform these changes by default.

## Next recommended work

1. [Concrete action, link] — why now; prerequisite; observable done condition.
2. [Optional independent next action, same fields.]

If no action is ready, identify the unblock decision or evidence needed. Keep unrelated future ideas in a brief deferred section. If the user has already chosen a direction, align recommendations with it and highlight conflicts instead of silently substituting a new direction.

## Limits

[Sources actually consulted, inaccessible history/local state/deployment/CI, incomplete search or mixed revisions, and what remains unverified.] Distinguish existing test evidence from tests you actually ran (status inquiry should not start execution).

### Compact example (synthetic)

Current phase: integrate the ingestion API. The handler is merged at main revision M2, but its end-to-end validation is not established. No previous report was available.

| Work | Current state | Remaining |
|---|---|---|
| #21 ingestion | merged via #22; unit check on PR revision H1 passed | integration test for M2 not found |
| #23 dashboard | blocked | depends on accepted ingestion contract |
| #24 docs | ready | independent of #23 |

Next: verify ingestion at M2 against the accepted contract, then unblock dashboard. Docs can proceed in parallel if the user chooses. Keep #21 open until acceptance is verified. Local changes and deployed revision are unknown. No writes or tests performed.

All IDs and revisions above are illustrative, not actual repository evidence.
