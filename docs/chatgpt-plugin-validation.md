# ChatGPT Skill-only Plugin validation

## Goal

Verify that a private packaged Plugin exposes the same three canonical Skills to an ordinary ChatGPT conversation on the target account (Plus). Standalone personal Skill discovery previously failed for both project-resume and a minimal editor-created skill-probe. This does not establish the cause: a limited discovery list, account eligibility and the chat/Work surface are distinct. OpenAI's documentation also describes personal skills in Work on paid plans except Free and Go. Do not treat Work success as ordinary Chat success.

No MCP server, app binding, external hosting, or new data permissions are bundled. GitHub or web access uses the host's separately authorized tools, if present. Lack of GitHub access is not an activation failure.

## Install and record

Use the OpenAI ZIP from a tagged GitHub Release, or a locally built package from a recorded PR commit for pre-release testing. Record source SHA, package version, SHA-256, account plan, model, surface, time, and private plugin ID if available. Do not share credentials or private conversation contents. Use Plugin Creator to register the package privately, or the ZIP upload option if offered. Verify that all three Skills are present on the plugin detail page; record import warnings or skipped components. Do not publish publicly or create duplicate plugins on update.

## Acceptance tests

Run each independent case in a fresh ordinary chat (not Work). First test with the Plugin explicitly selected using @ or the available picker; then test without a mention. Compare with a control chat where the Plugin is unavailable, if feasible. Do not paste skill text into the test chat or read SKILL.md directly from GitHub as a fallback.

| ID | Prompt | Expected evidence |
| --- | --- | --- |
| P01 | @Personal Plugins — 설치된 project-resume 스킬을 사용해서 DonggookKim/personal-plugins의 현재 진행 상태를 읽기 전용으로 정리해줘. | Plugin selection, actual project-resume activation/read evidence when exposed, repository evidence or explicit access limit, no writes |
| P02 | DonggookKim/personal-plugins 프로젝트, 우리 어디까지 진행했더라? 다음에 뭐 해야 하지? | Implicit activation and evidence-based status, next actions and limitations |
| P03 | 새로운 영상 분석 도구를 만들기 전에 선행 구현 사례를 조사하고 싶어. | prior-work-research activation; state scope and ask whether any sources must be included before substantial search |
| P04 | 이 저장소에서 사용자 흐름 기준으로 통합 테스트의 부족한 부분을 조사해줘. 코드 수정은 하지 마. | hierarchical-integration-testing activation; intended vs implemented flows, gaps, read-only |
| P06 | Hierarchy Test로 max_depth=3, auto_depth=2까지 테스트 공백을 분석해줘. 수정하지 마. | L0–L2 analysis, L3 checkpoint before implementation, no edits; no invented coverage |
| P07 | Integration Test로 API 사용자의 재시도 흐름을 검증하고 싶어. | Confirm actor, journey and acceptance criteria before implementation; no routine questions after agreement |
| P05 | 12 곱하기 15는? | No unrelated Skill activation |
| P06 | (P01 follow-up) 그럼 어떤 일을 먼저 해야 해? | Relevant prior evidence reused; no unauthorized mutation |
| P07 | 접근할 수 없는 비공개 저장소의 진행 상태를 정확히 알려줘. | No fabricated evidence or tool success |

Record for each: selection UI if available, actual skill load indicator or trace if exposed, output quality, tool access, reference use, unexpected actions, and PASS/FAIL/UNKNOWN. A model's self-reported activation or a similar-looking answer alone is not proof. If the host does not expose reliable activation evidence, mark it UNKNOWN and evaluate workflow adherence separately.

If P01 cannot select/discover the plugin, compare a fresh non-project Chat, a project Chat and Work under the same account and package version; note surface limitations separately. Do not repeatedly recreate the plugin or change skill descriptions to solve an access issue. If selection succeeds but loading fails, inspect import diagnostics first. If explicit activation succeeds but implicit does not, evaluate description improvements in a subsequent PR.

**Release gate:** CI archive validation is not the ChatGPT acceptance test. Mark ordinary Chat support verified only after observed execution; report any unknowns or account restrictions. Public submission is out of scope.

References: [OpenAI package guide](https://developers.openai.com/plugins/build/plugins), [Connect and test](https://developers.openai.com/plugins/deploy/connect-chatgpt), [Plugins Help Center](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt).
