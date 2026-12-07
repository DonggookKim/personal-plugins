# Prior-art review for this skill

Initial inspection: 2026-12-07. This is a design decision, not runtime or compatibility certification.

| Candidate | Verified scope | Disposition |
| --- | --- | --- |
| [ECC search-first](https://github.com/affaan-m/ECC/blob/0765f7a2ca2bd5df214d3aa7ba7e7ac19db8b189/skills/search-first/SKILL.md) | Coding-oriented discovery of existing packages, MCPs, skills and source, then implementation; references a researcher agent and environment-specific tools. [MIT repository license](https://github.com/affaan-m/ECC/blob/main/LICENSE) inspected. | Reuse as optional discovery workflow when available and read-only execution is enforceable; no bundled copy. Not a complete Chat-first research and approval workflow. |
| [Vercel find-skills](https://github.com/vercel-labs/skills/blob/773fb2c7bbf16781670a3520affc4abd0c6151ae/skills/find-skills/SKILL.md) | Skill catalog discovery and installation recommendations. | Reuse discovery where appropriate; not a general research or architectural decision workflow. No installation. |
| [Superpowers brainstorming](https://github.com/obra/superpowers/blob/main/skills/brainstorming/SKILL.md) | Requirements/design discussion and design approval. [Related research-step issue](https://github.com/obra/superpowers/issues/983). | Complement, do not duplicate design dialogue. |
| [agentskills-garden reuse-first](https://github.com/dhruvinrsoni/agentskills-garden/blob/main/skills/100-engineering/25-pragmatism/reuse-first/SKILL.md) | Internal utilities and declared dependency reuse with fit checks. | Reference; narrower than research and system selection. |
| [personal-plugins PR #3](https://github.com/DonggookKim/personal-plugins/pull/3) | Proposed upstream OpenCode delegation rather than a copied implementation. Draft, not merged. | Internal reference for evidence-based reuse decisions. |

## Decision
EXTEND_OR_COMPOSE at the workflow level: a small provider-neutral instruction layer for the gap between technical discovery and a human adoption decision. Add research-paper/model evidence checks, explicit approval boundaries, stopping criteria, and cross-environment fallback. Do not vendor upstream instructions, install external tools, or introduce a search service or MCP server. Existing tools handle actual discovery.

Scope: GitHub source and public web searches for research-before-coding, prior-art skills, and official ChatGPT/Codex skills documentation; not an exhaustive catalog or a security audit. No candidate was installed or run. The current source files and the linked commit history for ECC and Vercel were inspected; other moving links are not pinned. License and runtime compatibility must be confirmed separately before adopting any external code.
