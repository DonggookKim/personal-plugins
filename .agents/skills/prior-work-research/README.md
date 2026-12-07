# prior-work-research

A ChatGPT-first, Codex-compatible prior-work investigation and optional reuse decision workflow. The canonical source is [SKILL.md](SKILL.md) and its references. No scripts, MCP service or API key are required.

## Research routes
Classify the requested evidence before searching: Research (theory/papers), Implementation (software/code), Making (physical builds/video/designs). Mixed routes are supported. Before substantial interactive searching, ask once whether the user has any domain-specific sources that must be included, unless already resolved; report their actual coverage and any access gaps. See [search routes](references/search-routes.md). A broad survey does not require an adoption decision.

## ChatGPT
As of 2026-12-07, [standalone Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) are documented for eligible Business, Enterprise, Healthcare and Edu accounts. In supported accounts: Plugins > Skills > Add > Upload from your computer, then select the skill or ask for its workflow.

For a personal account, evaluate a private instruction-only plugin with [Plugin Creator](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) containing this same skill and references. No new MCP app is needed. Target invocation is @prior-work-research (plugin name); availability of personal plugin creation and web invocation must be tested. Do not equate a local desktop-only plugin with web availability.

Until native installation is confirmed, use the canonical file via the connected GitHub plugin or upload the folder's files to a Project. Example:
"Read the prior-work-research SKILL.md and its referenced decision template from DonggookKim/personal-plugins at the specified ref. Apply that workflow to this question: ... Report the ref and missing files/tools." This is manual instruction loading, not a native skill call. For a Project, add a short routing instruction to use the attached SKILL.md for relevant technology-selection requests.

## Codex
After approval, install or copy the canonical skill directory including references into the project's .agents/skills/ or the user's ~/.agents/skills/ directory. Invoke $prior-work-research or allow implicit selection. Keep the revision aligned with the ChatGPT copy.

## Status
Initial draft; no personal plugin created, no external skills installed, and native ChatGPT/Codex activation not tested. See references/evaluation.md for acceptance cases and references/prior-art.md for prior-art review. Related: #7 and #6.
