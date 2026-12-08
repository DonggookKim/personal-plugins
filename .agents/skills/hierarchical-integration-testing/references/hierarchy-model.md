# Hierarchy model and checkpoints

## Structural candidates

Use existing tests as evidence for behavior nodes. Extract target, inputs, outputs, pre/postconditions, assertions, fixtures, substitutes and exceptions. Identify real production call, data and state edges, including asynchronous producers/consumers and shared storage. Missing or mocked edges are leads, not proof of a gap.

Depth is the number of additional execution positions beyond the first in a bounded connected scenario. For A → B → C → D: L0 A/B/C/D; L1 AB/BC/CD; L2 ABC/BCD; L3 ABCD. For a single linear path of n positions and d <= n-1, the non-unit range count is d*n - d*(d+1)/2. This is a candidate count, not a test quota. For fan-in, e.g. A and B feeding C, include AC, BC and the joint A+B→C scenario at L2. For cycles, bound iterations using actual contracts, not infinite walks. Deduplicate equivalent scenarios, preserve causality and distinguish repeated execution positions from duplicate test functions.

Each candidate records scope, scenario, depth, child coverage IDs, obligation IDs, test mappings and evidence. The graph describes coverage containment, never execution order of tests. A missing or unnecessary intermediate implementation does not prevent exploring an upper candidate; unresolved assumptions may block dependent verification.

## Adaptive collaboration

- max_depth is the outer limit; auto_depth is the routine autonomous limit. Example only: max_depth=3, auto_depth=2. At L3, present the prior evidence and proposed L3 obligations, then wait for approval. Setting both equal permits routine automation throughout, but never overrides material intent/safety/authorization gates.
- Within auto_depth, ask only about consequential ambiguity, conflicting evidence, new user-intent or subsystem boundaries requiring a decision, or scope/cost/permission changes. Group questions and continue independent work. Above auto_depth, each layer needs approval before implementation, unless the user revises auto_depth or explicitly approves that layer. No silent approval from inactivity.
- At checkpoints, report analyzed ranges, obligations covered/reused/added, actual run results, defects and unresolved assumptions, exclusions and next-layer candidates/cost. Let the user proceed, strengthen the current layer, change either limit or stop. Record approved depth, scope, decision evidence and revision; after changed contracts invalidate stale decisions. Use existing repository records or the run report; no mandatory manifest.
- Upper-layer failures may expose a minimal lower-layer regression. Add or strengthen it when authorized and rerun affected higher tests. Preserve the original higher-level assertion if it proves an independent obligation.

See [research foundations](research-foundations.md) for inspiration and limits.
