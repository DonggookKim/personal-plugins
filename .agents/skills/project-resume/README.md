# project-resume (draft)

A read-only Agent Skill for reconstructing project progress and deciding what to do next. Source issue: [#12](https://github.com/DonggookKim/personal-plugins/issues/12).

Examples: "우리 어디까지 진행했더라?", "What is left on this project?", "$project-resume: focus on the release workstream." The same instructions should work with whatever authorized repository and context tools are available.

## Usage and installation candidates

- **Codex:** use the complete project-resume directory under a supported repository or user skills directory (this repo follows .agents/skills/). Verify that the client discovers the name and loads the skill and references before claiming installation success. Invoke explicitly or with a matching natural-language request.
- **ChatGPT:** test native Skill availability or a skill-only Plugin on an eligible surface. Until verified, supply SKILL.md and its references in a project or conversation manually as a fallback, then ask for a read-only status report using authorized GitHub tools. Manual loading is not native activation.
- Keep the directory intact when packaging; references are relative to SKILL.md. No shell, external agent, MCP server, API key or persistent state file is intrinsically required. Read access to project evidence is needed for reliable results.

Do not install, connect apps or change credentials automatically. Current draft does not include plugin manifests or platform-specific packaging. Actual ChatGPT and Codex discovery/activation remain untested.

## Files

- [SKILL.md](SKILL.md): canonical runtime procedure.
- [Evidence and state](references/evidence-and-state.md): claims, status classification, retrieval and dependency rules.
- [Report template](references/report-template.md): flexible output and synthetic example.
- [Evaluation](references/evaluation.md): scenarios, fixture packets, comparative evaluation plan.
- [Prior art](references/prior-art.md): initial research and design rationale.

Other personal skills can be used for subsequent approved work; none is required for orientation. No changes to project state should occur during a status-only request.
