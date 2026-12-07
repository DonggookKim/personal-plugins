# Prior art and design decision

Initial source inspection: 2026-12-07. These are reference candidates, not installed or validated dependencies. No upstream code or prompts are copied; no license or runtime compatibility claim is made.

| Candidate | Relevant approach | Gap for this skill |
|---|---|---|
| [GSD resume-project workflow](https://github.com/ctsstc/get-shit-done-skills/blob/main/.claude/get-shit-done/workflows/resume-project.md) | Recovers milestone, pending work and interrupted session state from planning artifacts; presents next options | Assumes its planning files and orchestration convention; not a GitHub-first, read-only status contract |
| [thieung/agent-skills handoff](https://github.com/thieung/agent-skills/blob/main/skills/handoff/SKILL.md) | Compact local checkpoint, targeted Git checks and stale-state detection | Centered on a saved handoff and continuing a task; project-wide issue/PR/CI/deployment reconciliation without a checkpoint is not its main purpose |
| [somnus-J-307/project-handoff-skill](https://github.com/somnus-J-307/project-handoff-skill/blob/main/skills/project-handoff/SKILL.md) | Handoff-based roadmap orientation, evidence rechecking and distinct delivery states | Broader session migration/packet workflow; project-resume should answer a plain status question without creating a handoff or switching sessions |

Decision: reuse existing handoff or roadmap artifacts as input when present; keep this skill a small provider-neutral read-only orientation procedure, grounded in existing repository and tracker evidence. Do not require GSD, a local handoff file, a new database or a migration tool. The differentiator is reconciling intent with present capability and giving actionable next choices across ChatGPT/Codex. This is an initial targeted scan, not exhaustive discovery. Revisit upstream fit if later evaluation finds that a narrower existing skill satisfies the contract.
