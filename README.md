# FRAVASHI

**The art of becoming.**  
기록하고, 의심하고, 다시 선택하라.

Fravashi는 자신의 경험에서 잠정적인 삶의 원칙을 발견하고, 그 원칙으로 살아보며, 다시 경험과 반례를 통해 수정하도록 돕는 범용 AI Agent Skill입니다. 조로아스터교의 이름과 AngraMyNew의 세계관 제작 방식에서 영감을 얻었지만, 특정 신앙이나 창시자의 가치를 따르도록 요구하지 않습니다. 평온한 삶, 돌봄, 관계, 신앙, 창작 등 무엇을 소중하게 여길지는 각자가 결정합니다.

> AI는 세계관의 저자가 아니라 산파입니다. 세계관의 저자와 소유자는 사용자입니다.

**v0.2.1 · 2026-12-03 · Skill-first MVP**

별도 앱, 회원가입, API 키, 백엔드가 없습니다. 이미 사용하는 AI에서 대화하고 하나의 Markdown 파일로 자신의 세계관을 가져갑니다. AI 제공자의 계정 및 이용 조건은 별도로 적용됩니다.

## 1. 1분 체험 (설치 없이)

1. [PROMPT.md](PROMPT.md)를 열어 전체 내용을 복사합니다. 지침은 6,769자(줄바꿈 포함, UTF-8 6,923바이트)로, GPT 지침 8,000자 제한 안에 들어갑니다. 제목부터 마지막 문장까지 복사하고, `SKILL.md`의 YAML 메타데이터는 복사하지 않아도 됩니다.
2. [ChatGPT](https://chatgpt.com/), [Gemini](https://gemini.google.com/), [Claude](https://claude.ai/) 중 원하는 AI에서 새 대화를 열고 붙여넣습니다.
3. 다음 메시지를 보냅니다.

```text
Fravashi 시작. 내 경험에서 내가 중요하게 여기는 것을 발견하고 싶어.
한 번에 하나씩 질문해 줘. 아직 기록을 저장하거나 원칙을 확정하지 마.
```

이전 기록이 있다면 최신 `FRAVASHI.md`도 함께 전달합니다. 첫날에 반드시 세계관을 완성할 필요는 없습니다.

## 2. 웹 및 GUI에서 사용하기

아래 방법은 기존 v0.2.0에서 확인한 공식 도움말(2026-12-03 기준)을 바탕으로 정리했습니다. 실제 메뉴 및 권한은 요금제, 기기, 지역, 조직 설정에 따라 다를 수 있습니다. 메뉴가 없으면 위의 일반 채팅 방식으로 사용하세요.

| AI | 추천 방식 | 지침 넣기 | 개인 기록 관리 |
| --- | --- | --- | --- |
| ChatGPT | Projects (프로젝트) | `PROMPT.md` 복사 | 프로젝트에 최신 파일 추가/교체, 개인 백업 |
| Gemini | Gems (젬) | `PROMPT.md` 복사 | 비공개 Gem의 Knowledge 파일 또는 현재 채팅 첨부 |
| Claude | Skills (스킬) | `dist/fravashi-skill.zip` 업로드 | 채팅 첨부 또는 권한을 준 개인 폴더 |
| Codex / Claude Code / Gemini CLI | Agent Skills | `SKILL.md`가 포함된 Skill 폴더 설치 | 허용한 개인 폴더, 승인 기반 파일 수정 |

### ChatGPT (GPT)

**프로젝트 방식으로 쓰는 게 좋겠습니다.** 새 프로젝트의 지침(Instructions)에 [PROMPT.md](PROMPT.md)를 붙여넣으세요. 맞춤형 GPT를 편집할 수 있는 환경이라면 기존 GPT의 Instructions에도 같은 지침을 사용할 수 있습니다. 맞춤형 GPT 생성·편집 메뉴의 제공 여부는 계정과 워크스페이스에 따라 달라질 수 있으므로 Projects를 기본 경로로 안내합니다.

**8,000자 제한 대응:** `PROMPT.md`는 줄바꿈 포함 6,769자입니다. README 전체나 예시 기록을 지침에 함께 붙이지 마세요. 개인 기록은 별도 파일로 첨부합니다.

1. [chatgpt.com](https://chatgpt.com/) 사이드바에서 새 프로젝트를 만들고 이름을 `Fravashi`로 지정합니다.
2. 프로젝트 설정의 **지침(Instructions)** 에 [PROMPT.md](PROMPT.md) 전체를 붙여넣습니다.
3. 프로젝트에서 새 채팅을 열고 `Fravashi 시작`이라고 입력합니다.
4. 첫 개정안을 검토한 후 승인합니다. AI가 제공한 전체 Markdown을 `FRAVASHI.md`로 내려받거나 복사해 개인 기기에 저장합니다.
5. 프로젝트 소스에 최신 파일을 추가합니다. 다음 대화에서도 이 파일을 기준으로 삼습니다. 개정 시 이전 파일은 개인 기기에 보관하고, 프로젝트에서 구버전을 제거하거나 새 파일로 명확히 교체합니다.

프로젝트 지침을 설정하는 것과 파일을 실제로 갱신하는 것은 별개입니다. 답변에 새 내용이 나왔다고 기존 업로드 파일이 자동으로 수정되지는 않습니다. 프로젝트 메모리 설정과 별개로 최신 승인본을 직접 보존하세요. Work에서 파일 접근 기능을 사용할 수 있다면, 개인 폴더를 지정하여 승인 후 업데이트하도록 할 수도 있습니다.

공식 문서: [ChatGPT 프로젝트](https://help.openai.com/ko-kr/articles/10169521-projects-in-chatgpt) · [맞춤형 GPT 생성 및 지원 전환](https://help.openai.com/ko-kr/articles/8554397-creating-and-editing-gpts)

### Gemini

**Gem 방식으로 쓰는 게 좋겠습니다.** Gemini 웹의 Gem은 재사용 가능한 지침과 지식 파일을 설정하는 기능입니다. 일반 Gem을 로컬 파일을 수정하는 Agent Skill 런타임과 동일하게 취급하지 않습니다.

1. PC에서 [gemini.google.com](https://gemini.google.com/)에 접속합니다.
2. 메뉴에서 **Gems → New Gem**을 선택합니다. UI에 따라 설정 메뉴 안에 있을 수 있습니다.
3. 이름을 `Fravashi`로 설정하고 Instructions에 [PROMPT.md](PROMPT.md) 전체를 붙여넣습니다.
4. 이미 저장한 세계관이 있다면 Knowledge의 파일 추가 메뉴를 이용해 최신 `FRAVASHI.md`를 등록합니다. 처음에는 파일 없이 시작해도 됩니다.
5. 미리보기에서 `Fravashi 시작`을 입력해 확인하고 Save를 누릅니다. 공유하지 않는 개인 Gem으로 사용하세요.
6. 새 개정본을 승인한 뒤에는 개인 파일로 저장하고, Knowledge 파일을 갱신하거나 새 채팅에 최신 승인본을 첨부합니다. Drive 파일 연결을 쓰는 경우에도 해당 파일의 실제 내용이 갱신됐는지 확인합니다.

공식 문서: [Gem 만들기 및 관리](https://support.google.com/gemini/answer/15146780?hl=en) · [Gem 지침 작성](https://support.google.com/gemini/answer/15235603?hl=en)

### Claude

**네이티브 Skill 방식으로 쓰는 게 좋겠습니다.** 터미널 없이 설치할 수 있습니다.

1. [dist/fravashi-skill.zip](dist/fravashi-skill.zip)을 다운로드합니다. 전체 리포지토리 ZIP이 아니라 이 파일을 업로드합니다.
2. [claude.ai](https://claude.ai/)에서 코드 실행 및 파일 생성 기능을 사용할 수 있도록 설정합니다(필요한 경우).
3. **Customize → Skills → + → Create skill → Upload a skill**로 들어갑니다.
4. ZIP을 올리고 `fravashi` 스킬을 활성화합니다.
5. 새 채팅에서 `Fravashi 시작`이라고 요청합니다. 원하는 경우 기존 `FRAVASHI.md`를 첨부합니다.
6. 승인된 개정본은 내려받아 개인 폴더에 보관합니다. 다음 세션에서는 최신 승인본을 제공합니다. Cowork 등 파일을 수정할 수 있는 환경에서는 개인 폴더 접근을 허용한 뒤 승인된 수정만 저장하도록 요청할 수 있습니다.

스킬은 행동 지침을 설치하는 것이지, 여러 대화의 개인 데이터를 자동으로 저장하는 시스템이 아닙니다. 스킬을 공유할 때 개인 기록을 ZIP에 포함하지 마세요.

공식 문서: [Claude 스킬 사용](https://support.claude.com/ko/articles/12512180-claude%EC%97%90%EC%84%9C-%EC%8A%A4%ED%82%AC-%EC%82%AC%EC%9A%A9%ED%95%98%EA%B8%B0) · [사용자 정의 스킬 만들기](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)

## 3. 파일 접근이 가능한 AI Agent (선택)

Codex, Claude Code, Gemini CLI 등 [Agent Skills 표준](https://agentskills.io/specification)을 지원하는 도구에서는 `dist/fravashi-skill.zip`을 풀어 `fravashi` 폴더 전체를 설치하면 됩니다. 이 폴더의 바로 아래에 `SKILL.md`가 있어야 합니다.

| 도구 | 프로젝트 범위 폴더 예시 | 사용자 범위 폴더 예시 |
| --- | --- | --- |
| Codex | `.agents/skills/fravashi/` | `~/.agents/skills/fravashi/` |
| Claude Code | `.claude/skills/fravashi/` | `~/.claude/skills/fravashi/` |
| Gemini CLI | `.gemini/skills/fravashi/` | `~/.gemini/skills/fravashi/` |

설치 및 프로젝트를 여는 작업은 파일 탐색기와 지원되는 GUI에서도 할 수 있습니다. 새 세션을 시작한 뒤 다음처럼 요청하세요.

```text
Fravashi 스킬을 사용해 줘. 내가 지정한 개인 폴더의 FRAVASHI.md만 읽어.
기존 기록이 없으면 대화부터 시작하고, 저장할 내용은 먼저 보여줘.
내 승인 전에는 파일을 만들거나 수정하지 마. Git push는 하지 마.
```

공개 스킬 리포지토리와 개인 데이터 폴더를 분리하세요. Git을 꼭 쓸 필요는 없습니다. 지원되는 파일 접근이나 스킬 등록 기능은 호스트에 따라 다릅니다.

참고: [Agent Skills 표준](https://agentskills.io/specification) · [OpenAI의 스킬 설치 경로](https://developers.openai.com/api/reference/cli) · [Gemini CLI Agent Skills](https://geminicli.com/docs/cli/skills/)

## 4. 세계관의 다섯 공간

| 공간 | 의미 |
| --- | --- |
| 불씨 Ember | 경험에서 나의 원칙을 발견한다. |
| 기억 Memory | 그 원칙이 생긴 맥락을 내가 승인한 내용만 기록한다. |
| 거울 Mirror | 반례와 다른 관점을 검토한다. |
| 선택 Choice | 원하는 경우 삶에서 작고 안전한 실험을 한다. |
| 흔적 Trace | 실제로 달라진 생각만 개정 이력에 남긴다. |

프라바시는 이 순서를 강제로 진행하지 않습니다. 한 가지 경험만 이야기해도 되고, 기록을 남기지 않아도 됩니다. 대화 자체가 목적일 수 있습니다.

### 사용 예시

```text
Fravashi, 최근 내가 자율성과 소속감 사이에서 갈등한 경험을 같이 검토해 줘.
```

```text
최신 FRAVASHI.md를 기준으로 내 원칙에 반례를 들어 봐.
기존 문서는 건드리지 말고 개정 후보만 보여줘.
```

```text
방금 보여준 개정안을 승인해. 나머지는 유지하고 새 버전 전체를 줘.
```

## 5. 파일과 버전 관리

기존의 다중 파일 구상을 MVP에서는 단일 문서로 통합했습니다. 일반 AI 채팅에서도 한 파일만 전달하면 계속 사용할 수 있기 때문입니다.

```text
my-fravashi/                    # 사용자 개인 폴더 (공개 저장소와 별도)
├── FRAVASHI.md                 # 최신 승인본: 공리, 세계관, 기억, 악상, 질문, 실험, 개정 이력
└── history/                    # 선택 사항: 이전 승인본
    └── FRAVASHI-v0.1.0.md
```

[빈 문서 템플릿](assets/FRAVASHI.template.md) · [가상 세계관 예시](examples/FRAVASHI.example.md)

- 최초 승인본은 `v0.1.0`, 그다음은 `v0.1.1`부터 순차적으로 증가합니다. 스킬 자체의 버전과 사용자 문서의 버전은 별개입니다.
- AI는 변경 전후, 이유, 관련 경험을 제시합니다. 사용자가 승인하거나 수정하거나 거절합니다.
- 파일 접근이 가능한 에이전트에서는 권한을 준 폴더 안에서 기존 승인본을 보존하고 변경합니다. 웹 채팅에서는 AI가 작성한 전체 개정본을 직접 저장합니다.
- 이전 버전으로 돌아가는 것도 새 개정으로 기록합니다. 저장된 과거 파일이 실제로 있어야 복원할 수 있습니다.
- 특정 AI에 종속되지 않습니다. 최신 승인본과 PROMPT.md를 다른 AI에 전달하면 이어서 검토할 수 있습니다. 모델별 답변은 달라질 수 있습니다.

## 6. 개인정보와 자율성

개인 경험은 기본 비공개로 다루세요. 이 패키지에는 데이터 전송 코드, 계정 시스템, 자동 게시 기능이 없습니다. 단, 사용 중인 AI 플랫폼에 파일과 대화를 전달하면 해당 플랫폼의 데이터 정책과 저장 방식이 적용됩니다. 로컬 폴더를 사용한다고 모델 처리까지 로컬에서 이루어지는 것은 아닙니다.

실명, 민감정보, 타인의 개인정보는 필요하지 않다면 지우고 전달하세요. 공개 GitHub에 `FRAVASHI.md`, 개인 백업, 원본 일기를 올리지 마세요. `.gitignore`는 보조 장치이지 보안이나 삭제를 보장하지 않습니다. 개인 데이터를 삭제할 때는 로컬 파일, 클라우드 사본, 채팅과 백업을 각각 확인해야 합니다.

Fravashi는 종교적 권위, 심리검사, 의료·정신건강 치료 서비스가 아닙니다. AI가 제안한 의미는 틀릴 수 있습니다. 삶의 가치에 정답을 부여하거나 창조적 성취를 인간의 가치와 동일시하지 않습니다. 사용자가 원하면 어떤 원칙도 거절할 수 있습니다.

## 7. 저장소 구조 및 배포

```text
fravashi/
├── README.md
├── SKILL.md                    # Agent Skills 표준; 핵심 지침 원본
├── PROMPT.md                   # SKILL.md 본문과 동일한 8,000자 이내 웹/GUI용 지침
├── CHANGELOG.md
├── .gitignore
├── assets/FRAVASHI.template.md
├── examples/FRAVASHI.example.md
├── tests/behavior.md
├── scripts/build.py            # 지침 길이 검증 및 설치 ZIP 생성
└── dist/fravashi-skill.zip      # Claude 및 범용 Agent 설치용
```

새 [GitHub 저장소](https://github.com/new)를 `fravashi`라는 이름으로 생성하고 이 리포지토리의 파일을 올리면 됩니다. 추천 주소는 `zarathucorp/fravashi` (해당 조직 권한과 이름 사용 가능 여부에 따라 다름). GitHub Pages는 필요하지 않습니다. README와 Release ZIP이면 배포할 수 있습니다. 저장소 공개 여부 및 배포 라이선스는 소유자가 결정하세요. 이 초안에는 임의로 라이선스를 부여하지 않았습니다.

스킬을 바꿀 때는 `SKILL.md`를 먼저 수정하고 저장소 루트에서 `python scripts/build.py`를 실행합니다. YAML frontmatter를 제외한 본문으로 `PROMPT.md`를 생성하고, 8,000자 제한(유니코드 문자 수, UTF-16 코드 단위, UTF-8 바이트 수를 모두 확인)을 검증한 뒤 설치 ZIP을 갱신합니다. 이 Python 스크립트는 배포자용이며 일반 사용자는 실행할 필요가 없습니다. [행동 테스트](tests/behavior.md)로 모델별 응답을 점검하세요. 현재 배포본은 파일 형식과 구성의 정적 검증을 대상으로 하며, 각 플랫폼에서 실제 설치하거나 장기 사용성을 검증한 것은 아닙니다.

---

AngraMyNew는 하나의 세계관. Fravashi는 각자가 세계관을 만드는 방법.
