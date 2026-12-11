# Personal Plugins

ChatGPT, Codex, Claude Code 등 Agent Skills 지원 에이전트에서 재사용할 개인용 Skill과 개발 도구 모음입니다. MKM 등 실제 프로젝트 코드는 복제하지 않습니다.

## Quick Start — GitHub Release

사용자는 main이 아니라 [GitHub Releases](https://github.com/DonggookKim/personal-plugins/releases)의 게시된 버전을 설치합니다. 아래는 `v0.1.1` 예시입니다. 해당 릴리스가 게시되었는지 먼저 확인하고 원하는 태그로 바꾸세요. 저장소가 비공개이면 접근 권한과 `gh auth login`이 필요합니다.

### ChatGPT — Skill-only Plugin (우선 검증 경로)

[GitHub Releases](https://github.com/DonggookKim/personal-plugins/releases)의 `personal-plugins-v0.1.1-openai.zip`을 사용합니다 (이 버전이 게시된 이후). CLI용 Marketplace ZIP이나 개별 Skill ZIP과 다른 파일입니다.

1. [ChatGPT Plugins](https://chatgpt.com/plugins)에서 Plugin Creator를 선택하거나 설치합니다.
2. 새 일반 채팅에서 `@plugin-creator`를 선택하고 OpenAI용 ZIP을 첨부합니다. "첨부된 패키지를 변경하지 말고 비공개 Skill-only Plugin으로 등록해줘. MCP 서버, 앱 연결, 공개 제출은 추가하지 마."라고 요청합니다. 계정에서 Plugin ZIP 업로드 메뉴가 제공되면 해당 메뉴를 사용해도 됩니다.
3. 생성된 Personal Plugins의 상세 페이지에서 세 Skill이 포함되었는지 확인하고, 필요한 경우 설치/활성화합니다.
4. 새 **일반 채팅**에서 `@Personal Plugins`를 선택할 수 있는지 먼저 확인합니다. 명시적으로 project-resume 사용을 요청한 다음 별도 새 채팅에서 자연어만으로 재시험합니다. [실행 검증 절차](docs/chatgpt-plugin-validation.md)를 따릅니다.

새 버전은 기존 Plugin에 업데이트하고 중복 생성하지 않습니다. GitHub의 원본 및 Release를 기준으로 하며 편집기에서 변경한 내용은 PR로 환원합니다. 개인 Skill과 Plugin의 설치 및 실행 권한은 별개이고, 플랜/제품/계정 정책에 따라 일반 채팅에서 실행이 제한될 수 있습니다. 패키지 검증이나 Plugin 생성 자체를 ChatGPT 실행 성공으로 간주하지 않습니다. 공개 제출은 별도 승인 후 진행합니다.

공식 안내: [Plugin 패키징](https://developers.openai.com/plugins/build/plugins), [설치 및 테스트](https://developers.openai.com/plugins/deploy/connect-chatgpt), [ChatGPT Plugins](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt).

### ChatGPT 개인 Skill (선택적 경로)

[GitHub Releases](https://github.com/DonggookKim/personal-plugins/releases)에서 아래 개별 ZIP을 다운로드합니다. CLI용 `personal-plugins-*.zip`과 구분하세요.

- `project-resume-v0.1.1.zip`
- `prior-work-research-v0.1.1.zip`
- `create-test-v0.1.1.zip`

[ChatGPT Plugins](https://chatgpt.com/plugins) → Skills → 추가(또는 만들기) → 컴퓨터에서 업로드에서 각 ZIP을 별도로 등록합니다. 개인용으로 설치하고 검사가 끝나면 일반 채팅에서 자연어로 사용합니다. 공개 Plugin 제출은 별도 절차이며 초기 사용 범위에는 포함하지 않습니다. 새 릴리스는 기존 Skill과 중복 등록되지 않도록 현재 UI에서 제공하는 업데이트/교체 절차를 사용하고, 설치 상태와 호출을 확인합니다. GitHub Release가 원본이며 에디터에서 개선한 내용은 PR로 환원합니다.

공식 안내: [ChatGPT Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).

### Claude Code / Codex — 한 줄 Skill 설치 및 업데이트 (권장)

아래 명령을 원하는 로컬 환경의 터미널에 복사하여 실행하세요. 최초 설치와 업데이트에 동일한 명령을 사용합니다. 에이전트 CLI 자체를 설치하지는 않습니다. Python 3.11 이상과 인터넷 연결이 필요하며 공개 Release를 사용하므로 GitHub 로그인, git clone, 관리자 권한은 필요하지 않습니다.

macOS / Linux / WSL (bash, zsh; curl 필요):

**Claude Code**
```bash
(set -e; p=$(mktemp); trap 'rm -f "$p"' EXIT; curl -fsSL https://raw.githubusercontent.com/DonggookKim/personal-plugins/main/scripts/install_skills.py -o "$p"; python3 "$p" --target claude)
```

**Codex**
```bash
(set -e; p=$(mktemp); trap 'rm -f "$p"' EXIT; curl -fsSL https://raw.githubusercontent.com/DonggookKim/personal-plugins/main/scripts/install_skills.py -o "$p"; python3 "$p" --target codex)
```

**두 에이전트 모두**
```bash
(set -e; p=$(mktemp); trap 'rm -f "$p"' EXIT; curl -fsSL https://raw.githubusercontent.com/DonggookKim/personal-plugins/main/scripts/install_skills.py -o "$p"; python3 "$p" --target all)
```

Windows 네이티브 PowerShell (Python Launcher `py` 필요):

```powershell
& { $p = Join-Path ([IO.Path]::GetTempPath()) ([IO.Path]::GetRandomFileName() + '.py'); try { Invoke-WebRequest -UseBasicParsing -ErrorAction Stop -Uri 'https://raw.githubusercontent.com/DonggookKim/personal-plugins/main/scripts/install_skills.py' -OutFile $p; py -3 $p --target all; if ($LASTEXITCODE -ne 0) { throw 'Skill installation failed' } } finally { Remove-Item -LiteralPath $p -ErrorAction SilentlyContinue } }
```

Windows에서도 `--target all`을 `--target claude` 또는 `--target codex`로 바꾸면 개별 설치할 수 있습니다. WSL과 Windows 네이티브 환경의 사용자 디렉터리는 별개이므로 각각 사용하는 환경에서 실행합니다.

- 최신 게시된 stable GitHub Release의 CLI ZIP과 SHA-256을 다운로드해 검증한 뒤, 배포용 Skill 디렉터리만 복사합니다. Release가 아직 게시 중이면 실패하며 재실행하면 됩니다. main의 미배포 Skill은 설치하지 않습니다.
- 사용자 전역 `~/.claude/skills/` (설정된 경우 `CLAUDE_CONFIG_DIR/skills`) 및 `~/.agents/skills/`에 설치합니다. Windows에서도 사용자 홈을 기준으로 합니다. 심볼릭 링크 권한이 없어도 동작하도록 독립 복사본을 사용합니다.
- 동일한 명령을 다시 실행하면 변경된 Skill을 교체하고, 새 Skill을 추가하고, 이전 Release에만 있던 설치기 관리 Skill을 제거합니다. 수정되지 않은 동일 버전은 건너뜁니다.
- 기존의 별도 설치 Skill 또는 직접 수정한 관리 Skill은 덮어쓰지 않고 오류를 반환합니다. 모든 대상의 충돌 여부를 먼저 확인합니다. 실행 도중 파일시스템 오류가 나면 일부 Skill만 갱신될 수 있으므로 원인을 해결하고 다시 실행하세요.
- 버전 고정/롤백: 명령의 `--target all` (또는 개별 대상) 뒤에 `--tag v0.1.1`처럼 게시된 태그를 추가합니다. `--uninstall`을 추가하면 설치기 관리 Skill만 제거합니다.
- 실행 후 새 세션에서 Claude Code `/project-resume`, Codex `$project-resume`으로 확인합니다. 릴리스 버전에 따라 다른 Skill 이름은 달라질 수 있습니다.

위 명령은 main에서 설치기 코드를 내려받아 실행합니다. 실행 전에 [설치기 원본](scripts/install_skills.py)을 검토할 수 있습니다. 설치기 자체까지 고정하려면 raw URL의 `main`을 검토한 commit SHA로 변경하세요. ZIP SHA-256은 손상 검출용이며 서명이나 설치기 자체의 인증을 대체하지 않습니다.

**기존 Marketplace 사용자는 중복 설치에 주의:** 아래 Marketplace 방식으로 설치된 personal-plugins는 이 설치기가 자동 제거하지 않습니다. standalone 방식으로 이전하려면 먼저 해당 에이전트에서 기존 personal-plugins Plugin을 제거하거나 비활성화하세요. 다른 Plugin/Skill은 변경하지 않습니다.

### CLI Marketplace 공통 준비 (기존 방식, 선택 사항)

macOS/Linux/WSL, GitHub CLI 및 unzip 설치:

```bash
TAG=v0.1.1
DIR="$HOME/.local/share/personal-plugins/$TAG"
mkdir -p "$DIR"
gh release download "$TAG" --repo DonggookKim/personal-plugins \
  --pattern "personal-plugins-$TAG.zip" --dir "$DIR"
unzip "$DIR/personal-plugins-$TAG.zip" -d "$DIR"
```

### Codex CLI

```bash
codex plugin marketplace add "$DIR"
codex plugin add personal-plugins@personal-plugins
codex plugin list
```

새 Codex 세션에서 자연어로 요청하면 관련 Skill의 자동 호출을 기대할 수 있습니다. 명시적 확인에는 `$project-resume`, `$prior-work-research`, `$create-test`를 사용합니다. 설치한 CLI가 plugin add를 지원하지 않으면 최신 CLI로 업데이트하거나 `codex` 실행 후 `/plugins`에서 marketplace의 personal-plugins를 설치합니다.

### Claude Code CLI

```bash
claude plugin validate "$DIR"
claude plugin marketplace add "$DIR"
claude plugin install personal-plugins@personal-plugins
claude plugin list
```

새 세션에서 자연어로 요청합니다. 명시적 확인에는 `/personal-plugins:project-resume`, `/personal-plugins:prior-work-research`, `/personal-plugins:create-test`를 사용합니다.

### 업데이트 및 롤백

Marketplace 방식으로 설치한 경우 새 버전의 Release를 위 Marketplace 공통 준비 명령으로 별도 디렉터리에 다운로드합니다. standalone 설치는 위 한 줄 명령을 재실행하세요. 해당 에이전트에서 기존 plugin과 marketplace를 제거하고 새 DIR로 설치 명령을 다시 수행하세요. 삭제는 이 Plugin의 등록에만 적용합니다. 이전 디렉터리를 남겨두면 같은 절차로 롤백할 수 있습니다.

```bash
# Codex
codex plugin remove personal-plugins@personal-plugins
codex plugin marketplace remove personal-plugins
# Claude Code
claude plugin uninstall personal-plugins@personal-plugins
claude plugin marketplace remove personal-plugins
```

새 세션에서 설치 목록 및 Skill 호출을 확인합니다. `create-test`는 이 변경 이후의 릴리스에서 `hierarchical-integration-testing`으로 이름이 바뀝니다. 위 v0.1.1 설치 예시는 기존 릴리스 기준입니다. 새 릴리스에서는 `hierarchical-integration-testing-v<버전>.zip`, `$hierarchical-integration-testing`, `/personal-plugins:hierarchical-integration-testing`을 사용하고 기존 개별 Skill과 중복 등록하지 않도록 교체하세요. GitHub main 변경은 설치된 Release에 자동 반영되지 않습니다. 기존에 같은 Skill을 개별 설치했다면 중복 로딩에 주의하세요.

## 포함된 Skill

| Skill | 목적 | 배포 |
| --- | --- | --- |
| [project-resume](.agents/skills/project-resume/SKILL.md) | 프로젝트 현황 및 다음 작업 복원 | Plugin |
| [prior-work-research](.agents/skills/prior-work-research/SKILL.md) | 선행 연구·구현·제작 사례 조사 | Plugin |
| [hierarchical-integration-testing](.agents/skills/hierarchical-integration-testing/SKILL.md) | Bottom-up 계층적 통합 검증 및 Top-down 사용자 관점 테스트 | Plugin |
| [opencode-benchmark](.agents/skills/opencode-benchmark/SKILL.md) | 이 저장소의 OpenCode 모델 비교 | 저장소 전용 (Release 태그 checkout 후 사용) |

범용 Skill 세 개는 CLI용 단일 Plugin, OpenAI용 Skill-only Plugin, 개인용 개별 Skill ZIP으로 배포합니다. 벤치마크는 저장소 루트의 코드·fixture 및 별도 upstream runner에 의존하므로 일반 Plugin에는 포함하지 않습니다. 실제 플랫폼별 자동 호출/행동 평가는 사용 과정에서 보완합니다.

## 개발 및 릴리스

- 원본은 `.agents/skills/`에 하나만 유지합니다. Agent Skills 규격 및 상대 경로 참조를 유지하고 특정 에이전트/도구를 필수로 가정하지 않습니다.
- main은 최신 통합본입니다. PR로 변경하고 main에 병합합니다.
- 배포는 저장소 전체 SemVer 태그 `vMAJOR.MINOR.PATCH`로 구분합니다. 수정 PATCH, 기능 추가 MINOR, 호환성 변경 MAJOR를 기본으로 합니다. 게시된 태그나 ZIP을 덮어쓰지 않습니다.
- PR에서 패키징 검증을 실행합니다. 태그 push 또는 GitHub 웹 Release 게시 시 Actions가 해당 태그의 소스로 ZIP 및 SHA-256 파일을 생성합니다. Release가 없으면 생성하고, 있으면 누락된 Asset만 추가합니다. 동일 이름의 기존 파일은 SHA-256을 비교하여 동일하면 유지하고 다르면 실패합니다. main 병합만으로 사용자용 Release는 변경되지 않습니다.

```bash
git switch main
git pull --ff-only
python3 scripts/package_release.py --version 0.1.0 --out dist
# 검증 후 (예시: 최초 버전; 이미 존재하는 태그는 재사용 금지)
git tag -a v0.1.0 -m "Release v0.1.0"
git push origin v0.1.0
```

웹에서 배포할 때는 [New release](https://github.com/DonggookKim/personal-plugins/releases/new)에서 새 SemVer 태그와 main을 선택하고 Publish release를 실행합니다. 태그 push와 release published가 모두 발생할 수 있으나 태그별 동시 실행을 직렬화하고 동일한 Asset은 건너뜁니다.

기존 태그의 Release만 삭제/재생성하거나 과거 Workflow가 실패한 경우에는 최신 main의 Workflow를 수동 실행할 수 있습니다. 과거 태그에 최신 Workflow가 없으면 웹에서 Release를 다시 생성하는 것만으로는 실행되지 않을 수 있습니다.

```bash
gh workflow run release.yml --ref main -f tag=v0.1.1
```

또는 Actions → Validate and release plugins → Run workflow → Branch: main → tag: v0.1.1을 선택합니다. 반드시 기존 태그의 커밋을 빌드하며 태그 이동/Asset 덮어쓰기는 하지 않습니다. 빈 Release는 삭제하지 않고 복구할 수도 있습니다. 동일 이름의 파일 내용이 다르면 새 버전으로 릴리스하거나 원인을 확인해야 합니다.

CLI Release ZIP에는 두 marketplace manifest와 각각의 host plugin manifest, 동일한 Skill 원본 복사본이 들어갑니다. 개별 ZIP에는 하나의 최상위 Skill 폴더와 SKILL.md 및 참조 파일이 들어갑니다. OpenAI ZIP은 루트 plugin.json(Agent Plugins 1.0) 및 skills/만 포함합니다. 세 종류 모두 동일 원본에서 생성하며 ZIP별 SHA-256 파일을 제공합니다. 생성물은 main에 커밋하지 않습니다. 게시 단계만 실패하면 같은 태그의 수동 실행으로 복구할 수 있습니다. 이미 배포된 패키지 내용을 변경할 때는 새 태그를 사용합니다. 실제 CLI 설치 테스트와 ChatGPT 일반 채팅에서의 Plugin 호출은 릴리스 검증 항목으로 유지합니다.

공식 규격: [Agent Skills](https://agentskills.io/specification), [Codex CLI](https://learn.chatgpt.com/docs/cli/reference), [OpenAI Plugin 패키징](https://developers.openai.com/plugins/build/plugins), [Claude Code Marketplace](https://code.claude.com/docs/en/plugin-marketplaces).

---

## OpenCode 벤치마크 및 위임 (개발자용)

## Codex → OpenCode 역할 분담

- Codex: 저장소 분석, 작업 분할, 상세 명세, 수용 기준, 독립 테스트, diff 리뷰, 검증된 commit 관리
- OpenCode: 지정된 작업 디렉터리에서 파일 수정, worker 테스트, 구현 결과 보고
- 사용자: 외부 모델 호출/과금과 최종 통합·병합 결정

일반 구현 위임은 설치된 upstream `$opencode-delegate` Skill을 사용합니다. 이 저장소의 [opencode-benchmark Skill](.agents/skills/opencode-benchmark/SKILL.md)은 같은 upstream runner를 호출해 모델 비교에 필요한 격리, numbered attempts, 로그, diff, 독립 평가만 추가합니다. 별도 OpenCode 실행 엔진을 복제하지 않습니다.

## 공개 Skill 선택

채택: [noorbakhsh09/opencode-delegate-skill](https://github.com/noorbakhsh09/opencode-delegate-skill)

- MIT 라이선스, Python 표준 라이브러리만 사용
- Codex가 JSON 명세를 만들고 `run_worker.py`가 `opencode run`을 blocking 방식으로 실행
- `--model`, `--timeout`, `--auto`, `--dry-run` 지원
- Codex가 실행 후 Git diff와 테스트를 독립 검증하는 역할 분리

함께 설치하지 않은 구현:

- [shinpr/sub-agents-skills](https://github.com/shinpr/sub-agents-skills): MIT, OpenCode를 포함한 여러 CLI와 권한/streaming/timeout을 지원하지만 현재 OpenCode 전용 흐름과 중복됩니다.
- [jrzmurray/opencode-dispatch](https://github.com/jrzmurray/opencode-dispatch): persistent server, session resume, worktree 수명주기가 필요한 대규모 병렬 작업에 적합하지만 Node 기반 구성 전체가 현재 범위보다 복잡하고 저장소 루트에서 명시적 LICENSE 파일을 확인하지 못했습니다.

현재 upstream Skill은 one-shot 실행입니다. OpenCode CLI 자체의 `--continue`/`--session` 기능을 runner가 노출하지 않으므로 실패 수정은 새 명세와 numbered attempt로 보존합니다. 실제 장기 세션 재개가 필요해질 때만 위 두 구현을 다시 평가합니다.

## 설치 및 현재 환경

Skill 설치 경로:

```text
~/.agents/skills/opencode-delegate/
├── SKILL.md
└── scripts/run_worker.py
```

현재 설치는 upstream Git checkout이며 Codex에서 `$opencode-delegate`로 인식됩니다. 처음 설치한 직후 Skill이 보이지 않는 기존 Codex 세션은 재시작하거나 새 세션을 열어야 합니다. 이미 설치되어 있다면 재설치하거나 인증을 초기화하지 않습니다.

새 환경에 동일한 upstream을 설치할 때만 다음을 사용합니다.

```bash
git clone https://github.com/noorbakhsh09/opencode-delegate-skill.git \
  ~/.agents/skills/opencode-delegate
```

2026-11-17 확인 환경:

- WSL2 Ubuntu, Codex CLI `0.169.0`
- OpenCode `v2.3.0`, NVM 경로 `~/.nvm/versions/node/v22.22.2/bin/opencode`
- OpenRouter credential: `opencode auth list`에서 `stored` 확인
- Git/GitHub CLI 정상, PR 저장소 push 권한 확인
- WSL 기본 `python3`은 3.8이며, 벤치마크 계약은 Python 3.11을 요구함. 독립 평가는 Windows Python 3.11에서도 검증함

NVM은 interactive shell에서 로드됩니다. 일반 터미널에서는 `opencode`가 바로 보이지만 비대화형 도구 셸에서는 PATH에 없을 수 있습니다. 벤치마크 러너는 WSL login shell에서도 실행 파일을 찾아 PATH를 전달합니다.

비밀값을 출력하는 `opencode auth export`는 사용하지 않습니다. 상태 확인은 다음으로 충분합니다.

```bash
opencode --version
opencode run --help
opencode auth list
opencode models
```

## 실제 프로젝트 구현 위임

Codex가 다음 형식의 task JSON을 저장소 밖 임시 경로에 작성합니다.

```json
{
  "objective": "구체적인 구현 결과",
  "scope": ["수정 대상과 동작"],
  "constraints": ["기존 계약과 금지 변경"],
  "acceptance_criteria": ["관찰 가능한 완료 조건"],
  "tests": ["python -m unittest tests.test_component -v"]
}
```

모델 호출 없는 검증:

```bash
python3 ~/.agents/skills/opencode-delegate/scripts/run_worker.py \
  --cwd /absolute/path/to/worktree \
  --task-file /mnt/d/CodexTemp/WSL/task.json \
  --model openrouter/z-ai/glm-5.3-flash \
  --dry-run
```

실제 호출은 사용자가 provider 비용과 데이터 정책을 확인한 뒤에만 수행합니다. `run_worker.py`가 완료까지 기다리므로 Codex의 반복 polling은 필요하지 않습니다.

```bash
set -o pipefail
python3 ~/.agents/skills/opencode-delegate/scripts/run_worker.py \
  --cwd /absolute/path/to/worktree \
  --task-file /mnt/d/CodexTemp/WSL/task.json \
  --model openrouter/z-ai/glm-5.3-flash \
  --timeout 1800 \
  --auto 2>&1 | tee /mnt/d/CodexTemp/WSL/opencode-runs/task-001.jsonl
```

OpenCode는 commit/push/merge하지 않습니다. Codex가 전체 diff와 테스트를 독립 검증하고, 문제가 있으면 수정 명세로 재위임한 뒤 검증된 작업 단위만 기존 PR에 commit합니다.

## 세 모델 설정

모델 ID는 [benchmarks/models.json](benchmarks/models.json) 한 곳에서 관리하며 Python 코드에 하드코딩하지 않습니다. 세 ID 모두 현재 `opencode models`의 정확한 항목으로 확인했습니다.

| 별칭 | OpenCode model ID | 상태 |
| --- | --- | --- |
| `deepseek` | `openrouter/deepseek/deepseek-v4.1-flash-1017` | 선택 가능, 이번 작업에서는 호출 안 함 |
| `glm` | `openrouter/z-ai/glm-5.3-flash` | 선택 가능, 이번 작업에서는 호출 안 함 |
| `nemotron` | `openrouter/nvidia/nemotron-3-ultra-550b-a55b:free` | 선택 가능, 이번 작업에서는 호출 안 함 |

가격, rate limit, provider 데이터 정책은 실행 시점에 다시 확인합니다. 무료 모델에도 비공개·개인·회사 데이터를 보내지 않습니다.

## 벤치마크

Stage 1은 점수 변화 감지기 신규 구현, Stage 2는 공통 fixture에서 reset timestamp와 threshold schedule을 확장합니다. 모델별 worker 디렉터리와 attempt 로그를 분리하며 공개 독립 evaluator는 worker 디렉터리에 복사하지 않습니다.

```bash
# 네트워크 추론/모델 호출 없음
python scripts/benchmark.py prepare --case stage1 --model deepseek
python scripts/benchmark.py dry-run --case stage1 --model deepseek

# 실제 모델 호출: 이번 작업에서는 실행하지 않음
python scripts/benchmark.py execute --case stage1 --model deepseek

# 모델 호출 없음: 독립 unittest 평가
python scripts/benchmark.py evaluate --case stage1 --model deepseek
```

`stage1`을 `stage2`로, 모델을 `glm` 또는 `nemotron`으로 바꿔 같은 조건으로 실행합니다. 반복 `execute`는 `.runs/logs/<stage>/<model>/001`, `002`처럼 첫 시도와 수정 결과를 분리합니다. 각 `result.json`에는 모델 ID, 실행 시간, 변경 파일, 범위 위반, worker 테스트, 세션 ID와 조회 가능한 usage/cost 필드가 기록됩니다. provider 청구 내역이 최종 비용 기준입니다.

## 안전 및 한계

- 모델 실행 전 clean worktree와 작업 범위를 확인합니다. benchmark의 `allowed_paths`는 사후 검증이며 OS sandbox가 아닙니다.
- timeout은 비용 상한이 아닙니다. 유료 실행 전 OpenRouter account limit를 별도로 설정합니다.
- worker 테스트 주장만으로 합격 처리하지 않고 독립 evaluator와 Codex 리뷰를 모두 수행합니다.
- API/auth/quota/rate-limit 실패는 코드 품질 실패와 분리합니다.
- 벤치마크 완료 전 일반적인 모든 Codex 구현에 OpenCode 위임을 강제하지 않습니다.

세부 계약과 evaluator는 [Score Detector 문서](benchmarks/score-detector/README.md)에 있습니다.
