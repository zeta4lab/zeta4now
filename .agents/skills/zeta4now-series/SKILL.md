---
name: zeta4now-series
description: >-
  Zeta4 Now(now.zeta4.net / zeta4lab/zeta4now) 심층 시리즈(주간 기획 연재·월간 특집호)
  기획·취재·한·영 동시 집필·표지/목차 관리·검증·PR·완결 운영 스킬. Claude Code, Codex,
  Gemini(Antigravity) 등 모든 에이전트가 시리즈 발제, 시리즈 메타 작성, 회차별 심층 기사
  작성(한국어·영어 동시 발행), 후속 화 추가, 시리즈 완결 처리를 수행할 때 사용한다.
---

# Zeta4 Now 심층 시리즈 작성 스킬 (`zeta4now-series`)

이 스킬은 [Zeta4 Now](https://now.zeta4.net)에 주간지 연재물(`serial`)이나 월간지 특집호(`special`) 성격의 심층 기사를 시리즈로 기획·집필·발행하는 공통 절차다. Claude Code, Codex, Gemini 등 모든 에이전트가 같은 규격과 품질 기준으로 작업하기 위해 사용한다.

원본 저장소는 `/home/zeta/github/zeta4lab/zeta4now` (`zeta4lab/zeta4now`)다.

---

## 1. 정본 문서 및 승인 경계 (필수 준수)

- **정본 우선**: 형식 계약·미디어 정책·정정 절차의 정본은 저장소의 [AGENTS.md](../../../AGENTS.md)와 [MEDIA_POLICY.md](../../../MEDIA_POLICY.md)다.
- **편집장 승인 경계**: 사용자(편집장)의 명시적 승인 없이 커밋, `push`, PR 생성, `main` 머지를 실행하지 않는다.
  - **"시리즈 발제 / 기획해"** → 시리즈 기획안(주제, 유형, 편수, 회차별 핵심 질문·설명 범위·1차 출처 후보)만 보고하고 멈춘다.
  - **"초안 써줘 / 작성해"** → 시리즈 메타(한·영)와 회차 초안(한·영)을 작성·로컬 검증까지만 마치고 커밋·PR 없이 편집장 승인을 기다린다.
  - **"PR 올려줘"** → 로컬 검증 통과 후 브랜치 생성·커밋·push·PR 생성까지만 수행하고 머지는 기다린다.
  - **"배포해 / 머지해"** → 최신 `main` 기준 로컬 검증 재통과 확인 후 squash merge하고 `now.zeta4.net` 실서비스 반영(`HTTP 200`)까지 확인해 보고한다.
- **작성 에이전트 식별자**:
  - `generated_by`: 실행 중인 에이전트에 맞게 `claude`, `codex`, `gemini` 중 실제 값을 쓴다(사람이 처음부터 직접 쓴 글만 `manual`).
  - `model`: 현재 실행 중인 실제 모델 ID를 쓴다(`unspecified` 금지).

---

## 2. 시리즈 유형 선택 (`serial` vs `special`)

| 유형 (`kind`) | 성격 | 추천 편수 | `status` 흐름 | `in_feed` 기본 전략 |
| :--- | :--- | :---: | :--- | :--- |
| **`serial`** (기획 연재) | 주간지·격주 연재물 | 3~7편 | `ongoing` → 마지막 편 발행 시 `completed` | 각 편 모두 `in_feed: true` (매 화 발행 시 메인 피드 + Bluesky 자동 노출) |
| **`special`** (특집호) | 월간지·계간지 이슈 묶음 | 3~6편 | 동시 발행이면 처음부터 `completed` (단기 순차면 `ongoing`) | 커버스토리(1편)만 `in_feed: true`, 동시 발행되는 나머지 편은 `in_feed: false` 권장 (메인 피드 도배 및 Bluesky 연속 게시 방지) |

- 이미 단건으로 발행된 기사들을 나중에 시리즈로 묶을 수도 있다. 기존 기사의 `slug`와 파일 경로는 절대 바꾸지 않고 front matter에 `series:` 블록만 추가한다.

---

## 3. 한·영 동시 발행 원칙 (기본값 — 필수)

편집장이 한국어 단독 또는 영어 단독을 명시적으로 지시하지 않는 한, **시리즈 메타 문서와 모든 회차 기사는 반드시 한국어본과 영문본을 함께 작성·발행**한다.

| 대상 | 한국어 경로 | 영어 경로 | 일치 조건 |
| :--- | :--- | :--- | :--- |
| **시리즈 메타** | `series/<series-slug>.md` | `series/en/<series-slug>.md` | 동일 `<series-slug>`, 영문본 `lang: en` 필수 |
| **시리즈 표지**(선택) | `series/<series-slug>/<file>.webp` | `series/en/<series-slug>/<file>.webp` | 영문본 `cover_alt`·`cover_credit` 영문 규격 |
| **회차 기사** | `news/<topic>/<YYYY>/<MM>/<article-slug>.md` | `news/en/<topic>/<YYYY>/<MM>/<article-slug>.md` | 동일 `<article-slug>`, 동일 `series.slug`·`series.part`, 영문본 `lang: en` 필수 |
| **기사 사진·도표** | `news/<topic>/<YYYY>/<MM>/<article-slug>/<file>.webp` | `news/en/<topic>/<YYYY>/<MM>/<article-slug>/<file>.webp` | 텍스트가 든 차트·인포그래픽·Mermaid는 영문본에 영문 라벨 버전 제작 |

- **한↔영 자동 연결**: 시리즈와 회차 기사 모두 같은 `slug`를 쓰면 `now.zeta4.net`에서 `/s/<series-slug>` ↔ `/en/s/<series-slug>`, `/a/<article-slug>` ↔ `/en/a/<article-slug>` 언어 전환 링크와 `hreflang`이 자동 연결된다.
- **영문본 규격**:
  - 시리즈 메타: [templates/series-en.md](../../../templates/series-en.md) 기준 (`lang: en`, `cover_credit: "Photo: ... · Source: https://... · License: ..."`).
  - 회차 기사: [templates/article-en.md](../../../templates/article-en.md) 기준 (`lang: en`, `series.label: "Part 1"` 또는 `"Cover Story"` 등 자연스러운 영문 라벨, `## Sources`, 말미 영문 검토 발행 고지).
  - 단순 직역이 아니라 영어권 독자가 한국·글로벌 맥락을 자연스럽게 이해할 수 있도록 전문 매거진 문체로 다듬는다.
- **소셜 자동 게시 참고**: `main` 머지 시 Bluesky 자동 게시는 **한국어 + `in_feed: true` 신규 기사만** 대상이며, `[시리즈명 · 라벨]` 접두어가 자동으로 붙는다. 영어 기사와 `in_feed: false` 기사는 자동 게시되지 않는다(필요 시 관리 화면에서 수동 게시).

---

## 4. 5단계 시리즈 제작 워크플로우

### 1단계: 시리즈 기획안 발제
1. `git -C /home/zeta/github/zeta4lab/zeta4now fetch origin`으로 최신 `series/`·`news/` 목록을 확인해 기존 연재·기사와 중복되지 않게 한다.
2. 아래 5가지를 정리해 편집장에게 제안하고 승인을 받는다.
   - **시리즈가 필요한 이유**: 왜 단건 기사 1편이 아니라 여러 편으로 나눠야 하는지
   - **유형과 호흡**: `serial`(주간 연재) vs `special`(월간 특집호), 총 편수(`planned_parts`)
   - **시리즈 슬러그·한/영 제목안**: 짧고 직관적인 영문 소문자-하이픈 `<series-slug>`
   - **회차별 설계 표**: 각 편 번호(`part`), 역할 라벨(`1부`/`커버스토리` 등), 핵심 질문, 다룰 정보·설명 구조, 주요 1차 출처 후보
   - **한국 맥락 연결 지점** 및 표지/차트/도표 시각화 구상

### 2단계: 시리즈 표지·메타 문서 작성 (한·영 쌍)
- 한국어 `series/<series-slug>.md`([templates/series.md](../../../templates/series.md))와 영어 `series/en/<series-slug>.md`([templates/series-en.md](../../../templates/series-en.md))를 함께 만든다.
- 필수 front matter: `slug`, `title`, `summary`, `kind`, `status`, `started_at`(KST `+09:00`), 영문본은 `lang: en`.
- 선택 front matter: `subtitle`(120자 이하), `topic`, `planned_parts`(1~100), `updated_at`, `outline`(미발행 예정 화 목록: `part`, `title`, 선택 `expected`), `cover`/`cover_alt`/`cover_credit`.
- **본문(기획 의도·편집자 서문)**: 2~4문단으로 왜 이 주제를 파고드는지, 어떤 순서로 읽으면 좋은지 적는다. 원시 HTML과 인라인 이미지는 금지한다(표지는 `cover:`로만 지정).
- **표지 이미지 원칙**: 저작권·라이선스가 확실한 고품질 사진이나 자체 제작 일러스트가 있으면 `cover:`로 넣는다. 억지로 저품질 이미지를 넣을 필요는 없다 — `cover:`를 생략하면 사이트가 세리프 타이포그래피 커버를 자동 렌더링한다.

### 3단계: 회차별 심층 기사 취재 및 집필 (한·영 동시)
1. **1차 자료 우선 검증**: 법령·판결문·공식 통계·공시·원논문·공식 기술 문서를 최우선으로 대조한다. 확인하지 못한 수치·전망은 추측하지 않고 `## 자료 참고 및 한계` / `## Notes on Data`에 사실 그대로 남긴다.
2. **정보성·중립성 원칙 (필수 — 작성자 비판·의견 금지)**:
   - 시리즈 기사는 독자의 **정보 습득과 깊은 이해를 돕는 설명형 콘텐츠**다. 작성자(AI)의 비판·훈계·단정적 가치판단(`## 판단:`, `## Verdict:`, `이 글은 ~라고 본다`, `~로 읽으면 안 된다`, 선정적 위기 프레임 등)을 넣지 않는다.
   - **보도량 편향 경계(특히 국내 정치·경제)**: 기사 수가 많은 쪽의 언론 프레임을 AI 의견처럼 증폭하지 않는다. 2차 기사 논조에 기대어 판단을 내리지 말고, 확인된 1차 데이터·제도·원리·역사적 배경을 구조적으로 설명한다.
   - 쟁점이나 상반된 해석이 존재하는 주제는 각 당사자·기관·전문가의 공식 입장과 근거를 출처에 귀속해 균형 있게 병기하되, AI가 어느 한쪽을 비판하거나 결론을 강요하지 않는다.
3. **시리즈 전용 편집 기준**:
   - **독립 완결성 + 누적 깊이**: SNS나 검색으로 3부부터 바로 들어온 독자도 그 편만으로 맥락을 이해할 수 있게 쓰되, 앞 편 내용을 길게 반복하지 않고 한 단계 더 깊게 설명한다.
   - **중복 목차 금지**: `now.zeta4.net`이 기사 상단 시리즈 목차 바·하단 이전/다음 화 내비게이션을 자동 렌더링하므로, **본문에 수동으로 전체 회차 링크 목록 박스를 넣지 않는다**(본문 설명상 특정 앞 편을 짚을 때만 자연스러운 인라인 링크 사용).
   - **장문 구성**: 내용을 명확히 드러내는 정보성 제목, 첫 절의 한눈에 보는 요약(`## 한눈에 보는 ...` / `## ... at a Glance`)과 비교 표, 원리·구조 해설, Mermaid 도표·자체 차트·공개 사진 등 멀티미디어, 실용 가이드, `## 자료 참고 및 한계` / `## Notes on Data`, `## 출처`(`## Sources`), 말미 검토 발행 고지.
   - H2 절이 4개 이상이면 사이트가 기사 상단에 **접이식 본문 목차(TOC)**와 **예상 읽기 시간**, **읽기 진행 바**를 자동 제공한다.
   - 문단과 목록 항목 안에서는 줄을 바꾸지 않고 한 줄로 쓴다.
4. **기사 `series` front matter**:
   ```yaml
   # 한국어본
   series:
     slug: <series-slug>
     part: 1
     label: "1부"        # 특집호면 "커버스토리", "데이터 분석" 등 역할 라벨 가능
     in_feed: true       # 특집호 동시 발행 부속 편은 false 권장
   ```
   ```yaml
   # 영문본 (반드시 같은 slug, 같은 part)
   series:
     slug: <series-slug>
     part: 1
     label: "Part 1"     # 또는 "Cover Story", "Data Analysis"
     in_feed: true
   ```
5. 후속 검증 일정이 있는 회차는 일반 기사와 동일하게 `tracking:` 블록도 함께 붙일 수 있다.

### 4단계: 후속 화 추가 및 시리즈 완결 처리
- **후속 화 추가 시**:
  - 새 회차 한국어·영문 기사 작성(`series.part` 순차 증가).
  - `series/<series-slug>.md`와 `series/en/<series-slug>.md`의 `outline`에서 이번에 발행한 `part`를 제거하고 `updated_at`을 갱신한다.
- **마지막 편 발행(완결) 시**:
  - 한국어·영어 시리즈 메타 모두 `status: completed`로 변경하고 `outline`을 비운다(키 제거).
  - `subtitle`에 연재 중 표기가 있었다면 `완결` / `Complete`로 정리하고 `updated_at`을 갱신한다.

### 5단계: 로컬 검증 · PR · 실서비스 확인
1. **로컬 계약 검증 (필수)**:
   ```bash
   cd /home/zeta/github/zeta4lab/zeta4now && \
   PYTHONDONTWRITEBYTECODE=1 ~/.local/bin/uv run \
     --with markdown-it-py==4.2.0 --with pillow==12.1.0 --with pyyaml==6.0.3 \
     python scripts/check_content.py .
   ```
   - `공개 콘텐츠 계약 검증을 통과했습니다.` 출력과 종료 코드 `0`을 반드시 확인한다.
   - 검증기가 시리즈 메타, 표지 이미지·출처, 기사↔시리즈 참조 무결성, 회차 중복, 한·영 `series(slug/part)` 일치까지 자동 검사한다.
2. **브랜치·PR 규칙** (편집장 승인 후):
   - 시리즈 개시(메타 + 1편 또는 특집호 일괄): 브랜치 `desk/series-<series-slug>`, 제목 `content: [시리즈] <시리즈 제목>`
   - 후속 화 추가/완결: 브랜치 `desk/<article-slug>`, 해당 회차 한·영 기사와 `series/[en/]<series-slug>.md` 갱신을 같은 PR에 묶어 올린다.
3. **머지 후 실서비스 반영 확인** (1~2분 내):
   ```bash
   for url in \
     "https://now.zeta4.net/s/<series-slug>" \
     "https://now.zeta4.net/en/s/<series-slug>" \
     "https://now.zeta4.net/api/series/<series-slug>" \
     "https://now.zeta4.net/api/series/<series-slug>?lang=en" \
     "https://now.zeta4.net/og/s/<series-slug>.png" \
     "https://now.zeta4.net/og/en/s/<series-slug>.png" \
     "https://now.zeta4.net/a/<article-slug>" \
     "https://now.zeta4.net/en/a/<article-slug>"; do
     printf "%s -> %s\n" "$url" "$(curl -s -o /dev/null -w '%{http_code}' "$url")"
   done
   ```
   - 모두 `200`인지 확인하고, 표지 이미지(`/media/...`)나 Mermaid 도표가 있으면 실제 브라우저 렌더링(이미지 로드·SVG 오류 0건)까지 확인해 편집장에게 보고한다.

---

## 5. PR 전 10초 자가 점검 체크리스트

- [ ] `series/<series-slug>.md`와 `series/en/<series-slug>.md` 한·영 쌍을 모두 작성했는가?
- [ ] 모든 회차 기사를 한국어(`news/...`)와 영어(`news/en/...`) 동일 `slug`·`series.slug`·`series.part`로 함께 작성했는가?
- [ ] `generated_by`와 `model`에 실제 실행 에이전트·모델명을 넣었는가?
- [ ] 특집호(`special`) 다건 동시 발행이라면 커버스토리 외 기사 `in_feed: false`를 검토했는가?
- [ ] 표지·본문 이미지 라이선스/캡션과 영문본 차트·Mermaid 영문 라벨을 맞췄는가?
- [ ] 작성자(AI)의 비판·훈계·단정적 평가(`## 판단:` 등) 없이, 1차 자료 기반의 정보성과 이해를 돕는 중립적 해설 톤을 지켰는가?
- [ ] `scripts/check_content.py .`를 통과했고, 편집장의 승인 범위를 넘지 않았는가?
