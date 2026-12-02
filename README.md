# zeta4now

`zeta4now`는 [Zeta4 Now](https://now.zeta4.net)가 공개하는 소식 문서의 원본 저장소다. 공개 GitHub 저장소
`zeta4lab/zeta4now`에 두며, 독자에게는 사이트의 기사와 기사 하단 갱신 기록으로 공개한다.
문서는 Markdown과 YAML front matter로 관리한다.

## 문서 위치

```text
news/<topic>/<YYYY>/<MM>/<slug>.md         # 한국어(기본)
news/en/<topic>/<YYYY>/<MM>/<slug>.md      # 영어 (lang: en 필수)
```

모든 문서는 다음 값을 반드시 포함한다.

- `title`: 제목
- `slug`: 같은 언어 안에서 고유한 문서 식별자(번역본은 같은 `slug`로 한↔영 연결)
- `topic`: 검색·분류에 사용하는 영문 소문자 또는 한글 식별자(`en` 제외)
- `lang`: 영어 기사(`news/en/...`)는 `en` 필수, 한국어 기사는 생략 또는 `ko`
- `published_at`: 기사 경로의 연·월과 일치하며 시간대가 포함된 ISO 8601 발행 시각
- `summary`: 목록에 표시할 요약
- `tags`: 선택 태그 목록
- `generated_by`: 작성 주체(`claude`, `codex`, `gemini`, `manual` 또는 자동 생성기 `zeta4s`, `zeta4now-mcp`)
- `model`: 사용한 모델(`manual`이면 `none`)

후속 확인이 필요한 기사는 다음 선택 값을 쓴다.

- `updated_at`: 발행 뒤 내용을 갱신한 시각. 시간대가 포함된 ISO 8601이며 `published_at`보다 앞설 수 없다.
- `tracking`: 추적 기사 표시. `status`(`ongoing` 또는 `closed`)와 `checkpoints`(`date`: `YYYY-MM-DD`, `note`: 120자 이하) 목록을 둔다. `ongoing`이면 확인 일정이 하나 이상 있어야 한다. 추적 결과를 반영해 갱신했으면 `last_update`(`at`: 시간대가 포함된 ISO 8601, `note`: 120자 이하)를 둔다. `at`은 `updated_at`보다 늦을 수 없다.

본문 끝에는 한국어 기사는 `## 출처`, 영어 기사는 `## Sources`와 원문 링크를 둔다. AI가 작성한 문서는 그 뒤에 고지를 붙인다. 데스크 발행 문서는
"검토해 발행" 고지를, 검토 없이 발행한 자동 생성 문서는 자동 생성 고지를 사용한다. 구체적인 형식은
[`templates/article.md`](templates/article.md), [`templates/article-en.md`](templates/article-en.md)와 [`AGENTS.md`](AGENTS.md)를 따른다.

## 사진과 동영상

사진은 기사 파일 옆의 `<slug>/` 디렉터리에 저장하고 Markdown 상대경로로 참조한다.

```text
news/ai/2026/08/2026-08-13-ai-daily.md
news/ai/2026/08/2026-08-13-ai-daily/data-center.webp
```

```markdown
![데이터센터 전경](./2026-08-13-ai-daily/data-center.webp)
```

동영상 파일은 저장하지 않으며 공식 원문으로 연결되는 HTTPS 링크만 사용한다. 사진의 사용 조건과
세부 규칙은 [`MEDIA_POLICY.md`](MEDIA_POLICY.md)를 따른다.

## 발행 흐름

기본은 **데스크 발행**이다.

1. 사용자가 Claude Code(휴대폰은 Claude 앱 Remote Control)에게 기사를 지시한다.
2. 에이전트가 공개 출처를 조사해 초안을 대화로 제시하고, 사용자가 데스크(검토·수정)한다.
3. 승인된 초안만 파일로 만들어 검증하고 `desk/<slug>` 브랜치의 GitHub PR로 올린다.
4. 사용자가 PR을 승인하면 `scripts/check_content.py` 로컬 검증을 통과한 뒤 `main`에 merge한다.
5. GitHub webhook이 조회·검색 서비스에 변경을 알리고 D1 검색 색인과 R2 사진 사본을 갱신한다.

에이전트가 따르는 세부 절차는 [`AGENTS.md`](AGENTS.md)에 있다.

API 키 기반 자동 발행 경로(`zeta4now-mcp`, `zeta4s`)는 2026-10-27에 폐기했다.

이 저장소에는 API 키, 토큰, 실행 로그를 저장하지 않는다.

## 저작권

이 저장소는 공개되어 있지만 오픈소스가 아니다. 사전 서면 허락 없이 복제하거나 재배포할 수 없으며, 자세한 조건은
[`LICENSE`](LICENSE)를 따른다.
