# Bounded conversation retrieval

Conversation context explains user intent and outstanding work; live repository evidence establishes current state. Never limit the latter to a chat date.

## Modes and anchor

- Default `last-day`: determine the most recent local calendar date D with substantive activity in the requested project/workstream before this invocation. Use the user's known or specified timezone; if unavailable, disclose the source timezone or uncertainty. Activity includes user work requests, decisions, substantive follow-ups and assistant work-result delivery (including completion in an older session without a new user message). Exclude unrelated conversation, routine status chatter and resume-only requests/reports from the anchor.
- Discover project-related sessions with activity on D, regardless of creation date. Start with D's messages and concise summaries; follow only relevant antecedents. Do not load each entire transcript.
- `extended`: expand to specific earlier messages or sessions when outstanding results, a material dependency, a referenced decision, conflicting evidence or insufficient context requires it. Record the reason. `full`: inspect accessible project history only on explicit user request; never claim inaccessible history was read.

## Outstanding work and checkpoint

Use the latest accessible, completed, same-scope resume report as a checkpoint when reliable. An invocation alone, a partial/failed report, or a report for a different scope does not establish coverage. Respect a user-specified comparison point separately.

Take the union of:
1. Relevant activity on D.
2. Material project changes and work results delivered after the reliable checkpoint (even if before D or in an older session). Without a checkpoint, make a targeted lookup for recent outstanding task requests/results, especially parallel or delayed deliveries; include potentially outstanding results before D that are relevant to current work. Prefer task/session metadata, summaries, explicit references and known open work over a chronological transcript crawl.
3. Previously pending, blocked or unresolved tasks whose current state needs reconciliation, including tasks initiated before the checkpoint.

Use actual result-delivery/completion timestamps when available, not the original request date. For example, a task requested Dec 5 and answered Dec 6 belongs in the outstanding-result check when other sessions were active Dec 7 and resume is invoked Dec 8 without an intervening report. Do not assume every old task is outstanding. Deduplicate by task identity/evidence (session, issue/PR, revision or result reference). Unchanged already-reported work is not a new delta, but keep unresolved gaps in the current inventory.

Distinguish acknowledgement (explicit user follow-up confirming receipt when supported), prior report coverage, user approval and independent verification. Unknown acknowledgement is not proof of unread status; a resume report is not approval. Never discard material newly delivered results merely because read receipts are unavailable.

## Retrieval budget and stopping

Start with targeted date/project queries or available session metadata. If the exact last date or checkpoint is not accessible, use the latest supported activity and label the anchor/coverage uncertain. Where no reliable checkpoint exists, prefer an initial bounded search of D and the preceding day for delayed results; extend only by specific task links, known unresolved work or evidence of material missed results. This is a search heuristic, not a cutoff that discards known older outstanding work. Do not scan all history to prove absence. Stop once material decisions, outstanding changes and actionable next steps are sufficiently supported, or available access is exhausted. A bounded or capped retrieval is not proof of completeness.

Do not assume access to history, session lists, exact timestamps, read receipts or native completion events. Use authorized retrieval when available, otherwise use current context and live repository evidence. Report unavailable/partial coverage, unknown counts and missing checkpoint; never fabricate activity dates, session IDs or results. Do not create persistent checkpoints or write private conversation content to a repository. The current report may serve as a future comparison point if accessible.
