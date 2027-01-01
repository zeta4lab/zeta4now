---
title: "Zeta4G Base v1.11.0 공개, 반복 조회와 에이전트 작업 기록의 변화"
slug: 2026-12-22-zeta4g-base-homebrew-launch
topic: zeta4
published_at: 2026-12-22T09:00:00+09:00
updated_at: 2027-01-01T15:11:29+09:00
summary: "제타포랩이 Homebrew로 공개한 Zeta4G Base v1.11.0은 반복 조회 때 메모리 증가를 줄이고 감사 기록이 추가되는 동안의 준비 상태 검사를 고쳤다. 개인 계정에서 허용한 에이전트의 작업 기록은 소유자의 CLI로 보낼 수 있다."
tags:
  - Zeta4G
  - Homebrew
  - Rust
  - 그래프데이터베이스
  - GraphRAG
  - MCP
  - openCypher
generated_by: codex
model: gpt-6
series:
  slug: zeta4g-base-launch
  part: 1
  label: "커버스토리 · 1부"
  in_feed: true
---

# Zeta4G Base v1.11.0 공개, 반복 조회와 에이전트 작업 기록의 변화

## 같은 쿼리를 여러 번 실행할 때

사용자가 문서를 열 때마다 같은 그래프를 조회하는 서비스라면 쿼리 한 번의 비용과 한 시간 뒤 서버에 남는 메모리를 따로 살펴야 한다. 제타포랩이 Homebrew로 배포한 [Zeta4G Base v1.11.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.11.0)은 읽기를 마친 트랜잭션의 불필요한 시각 정보를 회수하고, 노드 감사 기록을 한 건씩 검증한다.

예전에는 준비 상태 검사가 감사 기록을 읽는 도중 새 요청이 들어오면 아직 읽지 않은 기록을 가리키는 마지막 값과 비교할 수 있었다. 이번 버전에서는 두 값을 같은 시점에서 읽는다. 감사 기록이 정상인데도 서버가 요청을 받을 준비가 되지 않았다고 응답하는 경우를 줄이는 변경이다.

Zeta4 Now와 Zeta4G는 제타포랩이 운영한다. 이 특집은 공개 릴리스와 서명 명세, 설치 안내, 위키를 바탕으로 작성했다.

![Zeta4G Base가 하나의 중심 그래프 코어와 다섯 개 네이티브 도구 모듈을 Apple Silicon 및 Linux 개발 워크스테이션에 연결하는 구성을 시각화한 아이소메트릭 일러스트](./2026-12-22-zeta4g-base-homebrew-launch/hero-launch.webp)

*사진: Zeta4 Now 제작(AI 생성 이미지) · 출처: https://now.zeta4.net · 라이선스: Zeta4 Now 자체 제작*

| 항목 | Base v1.11.0 |
|---|---|
| 배포 경로 | 공식 Homebrew Tap 전용 (`brew install zeta4lab/tap/zeta4g`) |
| 지원 플랫폼 | macOS Apple Silicon(ARM64), Linux ARM64, Linux x86_64 (Intel Mac 미지원) |
| 포함 바이너리(5종) | `zeta4gd`(Base 서버), `z4g`(통합 CLI), `zeta4g-mcp`(MCP 브리지), `zeta4g-index`(RAG/GraphRAG 인덱서), `zeta4g-auth`(선택형 원격 OAuth 서버, `v1.2.0`부터 포함·자동 실행 안 함) |
| 핵심 기능 | 속성 그래프 + OpenCypher(HTTP `9044`·Bolt `9045`) + gRPC(`9046`) + DB별·공용 온톨로지 + 단일 MVCC 스냅샷 BM25 전문·HNSW 벡터 파생 색인 |
| Linux ARM64 검증 | strict openCypher TCK 3,897건, HTTP·Bolt·CLI 기능 검사 245건, 확장 검사 14건 |
| 체험·라이선스 | `Registered Use License 1.3`, 카드 없는 365일 무료 체험(Polar), 선택 구독 기기당 월 7,000원 또는 US$5, 만료 후 복구 모드(읽기·백업·내보내기) 제공 |
| 에디션 공개 범위 | 단일 노드 `Base`만 Homebrew로 공개 (`HA`·`GX` 클러스터 에디션 미출시) |
| 연동 | [Pantry 0.6.2](https://github.com/zeta4lab/zeta4g-plugins/releases/tag/v0.6.2)는 Codex·Claude Code·Antigravity CLI를 지원한다. Rust Bolt 드라이버는 별도로 설치한다. |
| 공식 상세 문서 | [Base 공식 위키(한국어)](https://github.com/zeta4lab/homebrew-tap/wiki/Home-ko) · [Pantry 공식 위키(한국어)](https://github.com/zeta4lab/zeta4g-plugins/wiki/Home-ko) |

## 1분 쇼츠로 보는 Zeta4G 공식 소개

제타포랩 공식 유튜브 채널([`@zeta4lab`](https://www.youtube.com/@zeta4lab))에는 어제 코딩 에이전트와 정한 결정을 다음 세션에서 다시 설명하지 않고 로컬 그래프 데이터베이스에 기억해 두는 흐름과 Homebrew 설치, 카드 없는 365일 무료 체험을 1분 안에 요약한 한국어·영어 공식 소개 쇼츠가 올라와 있다. 글로벌 독자용 [영문 소개 쇼츠(`Still re-explaining yesterday's decisions?`)](https://www.youtube.com/shorts/DUCXGlKG7cA)도 같은 채널에서 확인할 수 있다.

[어제 정한 걸 오늘 또 설명하나요? | Zeta4G #Shorts — Zeta4Lab 공식 유튜브](https://www.youtube.com/shorts/eHxZfTOZGOA)

## Homebrew로 설치하는 다섯 프로그램

`brew install zeta4lab/tap/zeta4g` 한 번으로 서버와 명령줄 도구, 문서 인덱서, MCP 브리지, 인가 서버를 설치한다. 로컬 질의를 시작하는 데 원격 OAuth 인가 서버를 띄울 필요는 없다.

```mermaid
flowchart LR
  Brew["Homebrew Tap\nzeta4lab/tap/zeta4g"] --> Bin1["zeta4gd\n단일 노드 그래프·전문·벡터 서버"]
  Brew --> Bin2["z4g\n통합 CLI · Cypher 셸 · 등록·관리"]
  Brew --> Bin3["zeta4g-index\n문서 수집 · 청킹 · GraphRAG 인덱서"]
  Brew --> Bin4["zeta4g-mcp\nMCP 브리지 (stdio · HTTPS)"]
  Brew --> Bin5["zeta4g-auth\n선택형 원격 OAuth 인가 서버"]
  Bin2 -->|"Bolt / gRPC / HTTP"| Bin1
  Bin3 -->|"gRPC 적재"| Bin1
  Bin4 -->|"HTTP / mTLS"| Bin1
  Bin5 -.->|"RFC 7662 토큰 검증"| Bin4
```

2026년 12월 21일 `v1.3.0` 다중 플랫폼 공개 이후 12월 26일 `v1.6.0`까지 이어진 공개 릴리스 흐름은 보안 강화와 다중 기기 개인 메모리 연동에 집중됐다.

- **[v1.3.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.0) (2026-12-21)**: 3개 지원 플랫폼 모두에서 `1.2.1`로부터의 네이티브 설치·업그레이드 검증을 마친 초기 다중 플랫폼 공개판으로, Linux ARM64 패키지가 공식 openCypher TCK strict 모드 3,897개 시나리오와 프로토콜 검증에 결부됐다.
- **[v1.3.1](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.1) (2026-12-23)**: 보안·정확성 패치로 `LOAD CSV`를 `core.toml`의 `[import] directory` 설정 및 `ingest.write` 권한 부여 전까지 기본 비활성화했고, `query.max_result_size`(기본 100,000행) 초과 결과를 묵시적 절단 대신 `CY-EXEC-004` 오류와 트랜잭션 롤백으로 처리하도록 변경했다(스트리밍 가능한 읽기 쿼리의 HTTP `/query/stream`·Bolt 경로 제외). 비기본 DB 백업 복원(`z4g admin restore --replace-database-id`)과 재시작 후 권한 유지, `zeta4g-index git --allow-ssh` 및 `git2 0.22.0`(`RUSTSEC-2026-0706` 해결)도 반영됐다.
- **[v1.3.2](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.2) (2026-12-24)**: 선택형 `zeta4g-auth`에서 토큰 갱신 시 선택적 `resource` 파라미터 생략을 허용하고(최초 승인 리소스 유지), Apple Silicon macOS(macOS 15·27 테스트)에서 발생하던 `database is locked` 기동 오류를 수정했다.
- **[v1.3.3](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.3) (2026-12-24)**: `--no-auth`로 시작한 DB에서도 같은 `local-test` 프로필 안에서 일회용 부트스트랩 자격으로 인증을 켤 수 있게 수정했으며, `local-test` 저장소는 제자리에서 `production`으로 전환할 수 없으므로 JSON 스냅샷 내보내기·가져오기가 필요하다는 제약도 명시했다.
- **[v1.4.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.4.0) (2026-12-25)**: 계정 단위 개인 메모리 자동 저장(`zeta4g-auth`·`zeta4g-mcp` 동반 업그레이드, Pantry `0.3.0-beta.10` 이상 연동)을 도입했다. 기본값은 꺼짐이며 브라우저 계정 설정에서 켜거나 프로젝트별 제외·철회가 가능하고, 동일 개인 프로젝트의 동시 정규화 요약 중복 제출을 원본 기록 1건과 원래 세션으로 통합한다.
- **[v1.5.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.5.0) (2026-12-25)**: 계정 단위 개인 GitHub 저장소 연결(Pantry `0.3.0-beta.11` 이상 연동)을 추가해, 한 번 기존 개인 프로젝트에 연결한 저장소를 다른 기기의 Codex와 Claude Code에서도 검증된 클론·worktree로 인식하게 했다.
- **[v1.6.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.6.0) (2026-12-26)**: 계정 단위 개인 폴더·GitHub 소유자 규칙(Pantry `0.3.0-beta.12` 연동)을 추가했다. 홈 기준 폴더와 GitHub 소유자 쌍·제외 규칙을 계정에 한 번 승인하면 두 클라이언트가 GitHub 조회 전 로컬에서 먼저 대조하며, 공식 위키에서는 DB별 온톨로지 범위(`--database`)와 Base 대용량 RAG 적재 한도도 함께 문서화됐다.

그 뒤 [v1.7.1](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.7.1)에서는 그래프 일부에 알고리즘을 실행할 수 있게 됐고 [v1.8.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.8.0)에서는 개인 기억에 연결한 파일과 커밋을 확인할 수 있게 됐다. [v1.9.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.9.0)은 승인한 저장소의 프로젝트 연결을, [v1.9.1](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.9.1)은 커밋 전 시간 초과 시 쓰기 취소와 같은 트랜잭션 안의 검색 일관성을 다룬다.

[v1.10.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.10.0)은 개인 CLI에서 비밀 값을 다루는 권한을 추가했다. 이어 [v1.11.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.11.0)에서는 소유자가 별도로 허용한 에이전트의 작업 단계를 전송할 수 있다. 원문 요청이 포함될 수 있으므로 운영자는 연결별 허용 목록을 확인해야 한다.

## 어떤 파일과 기능을 검증했나

[v1.11.0 릴리스 노트](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.11.0)에 따르면 세 플랫폼에서 새로 설치하고 1.10.0에서 올리는 절차를 확인했다. Linux ARM64에서는 같은 소스의 strict openCypher TCK 3,897건을 통과했고, 배포용 서버와 CLI로 기능 검사 245건과 확장 검사 14건을 통과했다. 첫 실행의 최대 메모리나 장기 사용량의 상한은 이 결과에서 알 수 없다.

설치 파일을 확인할 때는 `release-manifest.json`에 기록된 플랫폼별 파일명과 바이트 수, SHA-256을 대조한다. 명세의 서명 검증에는 신뢰한 공개키가 필요하다. 별도 Rust 드라이버 `zeta4g-driver` 0.2.0의 실서버 검증 대상은 Linux ARM64의 Base 1.5.0이다.

## 카드 없는 365일 무료 체험과 복구 모드

Zeta4G Base는 `Registered Use License 1.3`을 적용한다. [`license.zeta4.net` 한국어 안내](https://license.zeta4.net/base/ko/)와 [약관 원문](https://github.com/zeta4lab/homebrew-tap/blob/main/licenses/Registered-Use-1.3.txt)에 따르면, 사용자는 `z4g setup`으로 이메일 인증만 마치면 결제 카드 정보를 입력하지 않고도 기기 1대당 365일 동안 무료로 체험할 수 있으며, 결제 수단을 등록하지 않으면 기간 종료 시 자동 청구되지 않는다.

유료 이용을 선택할 때만 기기 1대당 월 7,000원 또는 US$5(등록 시 선택한 통화로 고정, Polar 결제)로 구독할 수 있다. 무료 체험과 유료 이용권이 모두 만료된 뒤에도 복구 모드(recovery mode)에서 기존 데이터를 읽고 백업·내보내기할 수 있으며, 라이선스 발급·갱신 과정에서 데이터베이스 내용, 질의, 문서, 상시 사용 텔레메트리는 전송되지 않는다. 개인 또는 소속 조직 내부 용도로 직접 통제하는 로컬·원격·클라우드 서버에서 실행할 수 있고, 제3자에게 유·무료 SaaS·호스팅·관리형 서비스로 제공할 때만 별도 서면 허가가 필요하다.

## 처음 설치할 때와 업그레이드할 때

처음 설치한다면 2부의 플랫폼별 다운로드 표와 3부의 별도 테스트 홈 절차부터 확인하면 된다. 기존 에이전트 메모리를 운영하고 있다면 3부의 업그레이드 순서와 4부의 권한 구분을 함께 확인해야 한다.

## 갱신 기록

- 2026-12-22: 제타포랩 공식 유튜브 채널(`@zeta4lab`)의 한국어·영문 Zeta4G 소개 쇼츠 영상과 재생 카드를 추가
- 2026-12-26: Zeta4G Base `v1.6.0`(v1.3.1~v1.6.0 릴리스 변화 및 v1.6.0 아카이브 크기), Pantry `0.3.0-beta.12`(Codex·Claude Code), `zeta4g-driver` `0.2.0`(Base 1.5.0 검증 범위), `zeta4g-tools` 보관 상태, Base·Pantry 공식 한국어 위키 링크를 반영하고 `v1.3.0` TCK 검증 기록과 최신 버전을 구분해 갱신
- 2027-01-01 · Base v1.11.0의 반복 조회, 작업 기록과 공개 패키지 검증 결과를 반영했다.

## 출처

- [Zeta4G Base v1.11.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.11.0)
- [Zeta4G Pantry v0.6.2](https://github.com/zeta4lab/zeta4g-plugins/releases/tag/v0.6.2)
- [Zeta4G Homebrew Tap 공식 위키 (한국어)](https://github.com/zeta4lab/homebrew-tap/wiki/Home-ko)
- [Zeta4G Pantry 플러그인 공식 위키 (한국어)](https://github.com/zeta4lab/zeta4g-plugins/wiki/Home-ko)
- [Zeta4G Base v1.6.0 릴리스 노트 및 서명 매니페스트](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.6.0)
- [Zeta4G Base v1.5.0 릴리스 노트](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.5.0)
- [Zeta4G Base v1.4.0 릴리스 노트](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.4.0)
- [Zeta4G Base v1.3.3 릴리스 노트](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.3)
- [Zeta4G Base v1.3.2 릴리스 노트](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.2)
- [Zeta4G Base v1.3.1 릴리스 노트](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.1)
- [Zeta4G Base v1.3.0 릴리스 노트 (초기 다중 플랫폼 공개 · Linux ARM64 TCK 검증 기준)](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.0)
- [zeta4lab/homebrew-tap — GitHub 저장소 및 Formula](https://github.com/zeta4lab/homebrew-tap)
- [Homebrew Formula (`Formula/zeta4g.rb`)](https://github.com/zeta4lab/homebrew-tap/blob/main/Formula/zeta4g.rb)
- [Zeta4G Pantry v0.3.0-beta.12 (Codex 릴리스)](https://github.com/zeta4lab/zeta4g-plugins/releases/tag/v0.3.0-beta.12)
- [Zeta4G Pantry zeta4g-pantry--v0.3.0-beta.12 (Claude Code 릴리스)](https://github.com/zeta4lab/zeta4g-plugins/releases/tag/zeta4g-pantry--v0.3.0-beta.12)
- [Zeta4G Driver v0.2.0 릴리스 노트 (`zeta4lab/zeta4g-driver`)](https://github.com/zeta4lab/zeta4g-driver/releases/tag/v0.2.0)
- [zeta4g-driver 0.2.0 — crates.io](https://crates.io/crates/zeta4g-driver/0.2.0)
- [zeta4lab/zeta4g-tools — 보관(archived)된 0.30.0 역사적 스냅샷](https://github.com/zeta4lab/zeta4g-tools)
- [Zeta4G Base Edition 설치와 구독 안내 (한국어)](https://license.zeta4.net/base/ko/)
- [Zeta4G Registered Use License 1.3 전문](https://github.com/zeta4lab/homebrew-tap/blob/main/licenses/Registered-Use-1.3.txt)
- [어제 정한 걸 오늘 또 설명하나요? | Zeta4G #Shorts — Zeta4Lab 공식 유튜브](https://www.youtube.com/shorts/eHxZfTOZGOA)
- [Still re-explaining yesterday's decisions? | Zeta4G #Shorts — Zeta4Lab 공식 유튜브](https://www.youtube.com/shorts/DUCXGlKG7cA)
- [Zeta4Lab 공식 YouTube 채널 (`@zeta4lab`)](https://www.youtube.com/@zeta4lab)
- [Zeta4Lab 공식 홈페이지](https://zeta4.net)

---

이 글은 공개 출처를 바탕으로 AI가 자동 생성한 초안을 검토해 발행했으며, 중요한 판단 전에는 연결된 원문을 확인해야 합니다.
