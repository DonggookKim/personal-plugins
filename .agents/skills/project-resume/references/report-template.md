# Status report template — table first

Use the user's language and standard Markdown (portable to chat, CLI and other clients). Default to the compact format below, not a narrative report. Internal evidence collection, delta reconciliation, status axes and read-only rules remain unchanged.

## Default output contract

For each distinct reporting unit selected by [session-scope.md](session-scope.md):

1. Heading: repository name (owner/name when needed), independent working path, or explicitly requested project/workstream. If the user named a subpath, identify that subpath in the heading.
2. One compact scope line: last work date/timezone, branch and SHA if known/applicable, checkpoint or current snapshot, and material retrieval limitations (including inaccessible evidence and incomplete discovery). Include observed time, discovered/reviewed counts or expanded scope reason only as supported and useful; never invent them. Non-Git paths need no branch.
3. Exactly one standard Markdown table with the following four columns, localized to the user's language.

| Work | Status | Progress | Remaining work |
|---|---|---|---|
| [Capability/task; link to relevant issue/PR if available] | [Summary status] | [Observed progress, evidence, meaningful delta] | [Next gap, blocker, prerequisite, decision or verification] |

4. Immediately below that table, write **Recommended next work:** followed by one or two sentences. Name the highest-value actionable next step and optionally an independent parallel task, with a short reason. If blocked, recommend the unblock action. Do not present agent recommendations as confirmed user priorities.

One task/goal per row, not one session or one issue by default. Use concise cells and link the relevant issue/PR, commit or check where available. Label unverified or reported-only claims. Emphasize genuinely new changes since a reliable comparable checkpoint in **bold**; do not emphasize inferred changes or fabricate a baseline. Compress unchanged completed work and omit irrelevant historical tasks, while retaining material open/blocked/deferred work and unresolved acceptance. Do not invent counts or percentages.

Use consistent localized summary states: complete, awaiting review/verification (distinguish when relevant), in progress, not started, blocked, deferred/excluded, unknown. Suggested display order is complete, awaiting review/verification, in progress, not started, blocked, deferred/excluded, unknown; adapt only to highlight material risk or user priority. Keep implementation, merge, review, tests and operation distinct in the progress/remaining cells as needed. Never infer a completed capability from a merged PR or label alone. Show discrepancies and cleanup suggestions in the relevant row without performing them.

If the user specifies a repository/path, only its table appears; if several distinct targets are explicitly requested, show one table for each. With no target specified, output one table per identifiable active reporting unit in the authorized context, including independent non-Git paths. Do not combine unrelated repositories into a single table or duplicate one unit through aliases. If a known target is inaccessible, show an unknown/verification-needed row or a concise limitation rather than fabricating progress or silently dropping it. Note discovery limits if other units may be missing. No empty or invented tables for unidentified targets.

Keep detailed timelines, stage matrices, separate change tables and extensive reasoning for explicit detailed follow-ups. A short follow-up need not reproduce a full resume. Preserve material blockers, user decisions and cross-unit dependencies even in the compact default.

## Synthetic example — unspecified target, two identifiable units

### example/ingestion

Scope: last work Dec 7, UTC+9; main M2; prior checkpoint Dec 6; chat coverage partial.

| Work | Status | Progress | Remaining work |
|---|---|---|---|
| #21 ingestion | Awaiting verification | **Merged via #22**; unit check passed at H1 | Integration test at M2; closed issue acceptance unresolved |
| #24 docs | Not started | Confirmed ready and independent | Write fixture documentation |
| #23 dashboard | Blocked | Depends on accepted ingestion contract | Verify #21 first |

**Recommended next work:** Verify ingestion at M2 to unblock the dashboard. Documentation can proceed independently.

### example/client

Scope: last work Dec 5, UTC+9; main S2; current snapshot; earlier chat unavailable.

| Work | Status | Progress | Remaining work |
|---|---|---|---|
| #11 recommendation tool | Awaiting verification | Engine unit tests passed at S2; deployment at S1 | Align deployment and verify live client invocation |

**Recommended next work:** Verify deployment alignment and client invocation before claiming operational completion.

If the request names only example/client, output only the second section. These are synthetic IDs and revisions; no real project evidence is implied.
