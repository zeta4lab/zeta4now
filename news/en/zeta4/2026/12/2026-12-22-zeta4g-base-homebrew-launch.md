---
title: "A Rust Graph Database in One Brew Command: Zeta4G Base on Homebrew Through v1.6.0"
slug: 2026-12-22-zeta4g-base-homebrew-launch
topic: zeta4
lang: en
published_at: 2026-12-22T09:00:00+09:00
updated_at: 2026-12-26T13:30:00+09:00
summary: "Zeta4Lab distributes its single-node Rust graph database, Zeta4G Base, via its official Homebrew Tap—progressing from the initial v1.3.0 launch to v1.6.0 as of December 26, 2026. This updated cover story traces the five-binary package, the v1.3.0 to v1.6.0 release history, historical v1.3.0 TCK evidence, the 365-day card-free trial, Base-only release scope, Pantry 0.3.0-beta.12 for Codex and Claude Code, and the official wikis."
tags:
  - Zeta4G
  - Homebrew
  - Rust
  - graph-database
  - GraphRAG
  - MCP
  - openCypher
generated_by: gemini
model: gemini-4-neon-high
series:
  slug: zeta4g-base-launch
  part: 1
  label: "Cover Story · Part 1"
  in_feed: true
---

# A Rust Graph Database in One Brew Command: Zeta4G Base on Homebrew Through v1.6.0

## Zeta4G Base on Homebrew at a Glance (v1.3.0 to v1.6.0)

Zeta4Lab distributes the single-node `Base` edition of `Zeta4G`, its Rust-based graph database, through the official Homebrew Tap ([`zeta4lab/homebrew-tap`](https://github.com/zeta4lab/homebrew-tap)). When this special issue first published on December 22, 2026, the current public release was the multi-platform [v1.3.0 release](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.0) (published December 21, 2026). Following security patches and cross-device personal memory updates, the latest public release as of December 26, 2026 is [v1.6.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.6.0). Developers on Apple Silicon macOS, Linux ARM64, and Linux x86_64 can run `brew install zeta4lab/tap/zeta4g` to install five native binaries at once: the database server (`zeta4gd`), unified CLI (`z4g`), MCP bridge (`zeta4g-mcp`), RAG/GraphRAG indexer (`zeta4g-index`), and optional standalone OAuth authorization server (`zeta4g-auth`).

Zeta4 Now is also operated by Zeta4Lab; this updated cover story draws strictly from public GitHub releases, signed release manifests, the Homebrew Formula, public license terms, and the official documentation wikis. Only the single-node `Base` edition is publicly distributed via Homebrew; the `HA` and `GX` cluster editions are not publicly released. For complete installation, operational runbooks, and troubleshooting references, see the [Zeta4G Homebrew Tap Wiki](https://github.com/zeta4lab/homebrew-tap/wiki) and the [Zeta4G Pantry Plugins Wiki](https://github.com/zeta4lab/zeta4g-plugins/wiki).

![Isometric architectural editorial illustration depicting a glowing emerald crystalline graph core connecting five modular tools to Apple Silicon and Linux workstations](./2026-12-22-zeta4g-base-homebrew-launch/hero-launch.webp)

*Photo: Zeta4 Now (AI-generated image) · Source: https://now.zeta4.net · License: Zeta4 Now Original*

| Category | Zeta4G Base Public Specification (Latest `v1.6.0` as of Dec 26, 2026) |
|---|---|
| Distribution | Official Homebrew Tap only (`brew install zeta4lab/tap/zeta4g`) |
| Supported platforms | Apple Silicon macOS (ARM64), Linux ARM64, Linux x86_64 (Intel Macs unsupported) |
| Bundled binaries (5) | `zeta4gd` (Base server), `z4g` (unified CLI), `zeta4g-mcp` (MCP bridge), `zeta4g-index` (RAG/GraphRAG indexer), `zeta4g-auth` (optional remote OAuth server, bundled since `v1.2.0`, not auto-started) |
| Core capabilities | Property graph + OpenCypher (HTTP `9044` & Bolt `9045`) + gRPC (`9046`) + shared & per-database ontologies + single-MVCC-snapshot BM25 full-text & HNSW vector search |
| Standards verification | Initial multi-platform `v1.3.0` (Dec 21, 2026) release notes bind Linux ARM64 Base and CLI packages to all 3,897 strict openCypher TCK scenarios and protocol checks, with `1.2.1 -> 1.3.0` upgrade checks on all 3 platforms (`v1.6.0` notes do not publish a separate TCK count) |
| Trial & license | `Registered Use License 1.3`, 365-day card-free trial via Polar, optional US$5 or ₩7,000 per device/month, recovery mode (read/backup/export) after expiry |
| Public edition scope | Single-node `Base` only on Homebrew (`HA` and `GX` cluster editions are not publicly released) |
| Agent & driver ecosystem | `Zeta4G Pantry` (`0.3.0-beta.12`) for Codex CLI and Claude Code in [`zeta4lab/zeta4g-plugins`](https://github.com/zeta4lab/zeta4g-plugins); Rust Bolt driver [`zeta4g-driver`](https://github.com/zeta4lab/zeta4g-driver) `0.2.0` (live-tested on Linux ARM64 Base `1.5.0`) |
| Official wikis | [Base Homebrew Tap Wiki](https://github.com/zeta4lab/homebrew-tap/wiki) · [Pantry Plugins Wiki](https://github.com/zeta4lab/zeta4g-plugins/wiki) |

## Watch the Official Zeta4G Intro Short

The official Zeta4Lab YouTube channel ([`@zeta4lab`](https://www.youtube.com/@zeta4lab)) has published both English and Korean intro Shorts summarizing Zeta4G Base's core pitch—running a local graph database on Apple Silicon or Linux so coding agents retain yesterday's decisions instead of re-explaining them every session, paired with Homebrew installation and the 365-day card-free trial. A [Korean intro Short](https://www.youtube.com/shorts/eHxZfTOZGOA) is also available on the same channel.

[Still re-explaining yesterday's decisions? | Zeta4G #Shorts — Official Zeta4Lab YouTube](https://www.youtube.com/shorts/DUCXGlKG7cA)

## Five Native Rust Binaries and the Evolution from v1.3.0 to v1.6.0

Running retrieval-augmented generation (RAG), GraphRAG, or persistent memory for AI coding agents on a developer workstation or self-managed server often requires gluing together a graph database, a keyword search engine, a vector index, a document ingestion pipeline, and an MCP gateway across separate runtimes. As defined in [`Formula/zeta4g.rb`](https://github.com/zeta4lab/homebrew-tap/blob/main/Formula/zeta4g.rb), Zeta4G Base packages those capabilities into five native Rust binaries with no JVM or external runtime dependency. Across all five compressed `.tar.gz` archives combined, the `v1.6.0` footprint is 31.51 MiB on macOS ARM64, 33.52 MiB on Linux ARM64, and 36.09 MiB on Linux x86_64 (compared with 31.03 MiB, 33.01 MiB, and 35.53 MiB in the initial `v1.3.0` release).

```mermaid
flowchart LR
  Brew["Homebrew Tap\nzeta4lab/tap/zeta4g"] --> Bin1["zeta4gd\nSingle-node graph, full-text, vector server"]
  Brew --> Bin2["z4g\nUnified CLI, Cypher shell, admin & enrollment"]
  Brew --> Bin3["zeta4g-index\nDocument ingestion & GraphRAG indexer"]
  Brew --> Bin4["zeta4g-mcp\nMCP bridge (stdio or HTTPS)"]
  Brew --> Bin5["zeta4g-auth\nOptional remote OAuth server"]
  Bin2 -->|"Bolt / gRPC / HTTP"| Bin1
  Bin3 -->|"gRPC ingest"| Bin1
  Bin4 -->|"HTTP / mTLS"| Bin1
  Bin5 -.->|"RFC 7662 introspection"| Bin4
```

Between the initial multi-platform `v1.3.0` launch on December 21 and `v1.6.0` on December 26, 2026, public Homebrew releases focused on operational hardening and account-scoped personal memory across devices:

- **[v1.3.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.0) (Dec 21, 2026)**: Initial multi-platform Homebrew release covered in this series, passing native `1.2.1 -> 1.3.0` install and upgrade checks across all three platforms and binding the Linux ARM64 Base and CLI packages to the 3,897-scenario strict openCypher TCK and protocol checks.
- **[v1.3.1](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.1) (Dec 23, 2026)**: Security and correctness patch. Disabled `LOAD CSV` until `[import] directory` is configured in `core.toml` and `ingest.write` is granted; changed results exceeding `query.max_result_size` (100,000 rows default) to fail with `CY-EXEC-004` and roll back the transaction rather than truncating silently (streamable read queries over HTTP `/query/stream` and Bolt remain uncapped); fixed cross-restart non-default database backup restores (`z4g admin restore --replace-database-id`) and privilege persistence; added `zeta4g-index git --allow-ssh` with `git2 0.22.0` (resolving `RUSTSEC-2026-0706`).
- **[v1.3.2](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.2) (Dec 24, 2026)**: Fixed two `zeta4g-auth` issues—allowing OAuth token refreshes that omit the optional `resource` parameter to keep the originally approved resource, and resolving the `database is locked` startup failure on Apple Silicon macOS (tested on macOS 15 and macOS 27).
- **[v1.3.3](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.3) (Dec 24, 2026)**: Fixed `zeta4gd` so databases started with `--no-auth` can turn on authentication within the same `local-test` profile via a one-time bootstrap credential, while explicitly noting that `local-test` storage cannot switch in place to `production` (requiring JSON snapshot export and import).
- **[v1.4.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.4.0) (Dec 25, 2026)**: Introduced account-wide personal memory autosave (upgrading `zeta4g-auth` and `zeta4g-mcp` together, paired with Pantry `0.3.0-beta.10+`). Autosave starts off, is enabled, scoped by project exclusions, or revoked in browser account settings, deduplicates concurrent normalized summaries in one personal project into one original record and session, and allows interrupted saves to reconcile without creating duplicates.
- **[v1.5.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.5.0) (Dec 25, 2026)**: Added account-level personal repository registration (paired with Pantry `0.3.0-beta.11+`), letting an owner link a GitHub repository to an existing personal project once so Codex and Claude Code recognize verified clones and linked worktrees on other devices.
- **[v1.6.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.6.0) (Dec 26, 2026)**: Added account-wide personal folders and GitHub owner rules across devices (paired with Pantry `0.3.0-beta.12`), checked locally before contacting GitHub while still requiring individual repository links and existing personal projects with write access. The Base `1.6.0` public wiki also documents database-scoped ontologies (`--database`) and Base large-RAG ingestion limits.

## Historical TCK Evidence, Drivers, and Signed Supply-Chain Artifacts

Evaluating query compatibility and supply-chain provenance requires separating historical release records from newer patch notes. The strict [openCypher](https://opencypher.org/) Technology Compatibility Kit (TCK) record of 3,897 passing scenarios and protocol checks is explicitly documented in the **`v1.3.0` release notes for the Linux ARM64 packages**; subsequent releases (`v1.3.1` through `v1.6.0`) document targeted fixes and account-scoped features without publishing a separate re-run TCK figure.

On the client side, `zeta4gd` exposes HTTP/HTTPS (`9044`), Bolt `4.4` and `5.0`–`5.4` (`9045`), and gRPC (`9046`), allowing direct connections from standard Python (`neo4j`) and Node.js (`neo4j-driver`) Bolt drivers. Zeta4Lab also published the standalone Apache-2.0 Rust Bolt driver [`zeta4lab/zeta4g-driver`](https://github.com/zeta4lab/zeta4g-driver) `v0.2.0` on [crates.io](https://crates.io/crates/zeta4g-driver/0.2.0) on December 26, 2026; its live integration evidence (302 default tests plus 21 live tests) was verified against official Linux ARM64 **Base `1.5.0`**, and is explicitly not claimed as a full Base `1.6.0` interoperability test. Separately, the earlier [`zeta4lab/zeta4g-tools`](https://github.com/zeta4lab/zeta4g-tools) repository is now archived as a retired `0.30.0` historical snapshot under Apache-2.0; current supported `z4g` CLI binaries are distributed through `zeta4lab/homebrew-tap`.

Every release continues to ship verifiable supply-chain evidence. The `v1.6.0` release includes SHA-256 checksums (`checksums-1.6.0.sha256`), a signed release manifest (`release-manifest.json` and `release-manifest.signature`), the pinned public verification key (`production-release-signing-v2.pub`), a CycloneDX SBOM (`zeta4g-1.6.0-sbom.cdx.json`), a license BOM (`zeta4g-1.6.0-license-bom.json`), and third-party notices (`zeta4g-1.6.0-NOTICE`). The Homebrew Formula itself is generated deterministically from the signed release manifest rather than hand-edited.

## 365-Day Card-Free Trial and Zero-Lock-In Recovery Mode

Zeta4G Base distributes under `Registered Use License 1.3`. As documented on the [Zeta4G Base English guide](https://license.zeta4.net/base/en/) and [Registered Use License 1.3](https://github.com/zeta4lab/homebrew-tap/blob/main/licenses/Registered-Use-1.3.txt), completing email verification through `z4g setup` starts a **365-day trial per device with no credit card required**, ending without any charge if no payment method is added.

Users who opt to continue afterward can subscribe through Polar at **US$5 or ₩7,000 per device per month** in the currency selected at enrollment. If trial and paid access both expire, the server enters **recovery mode**, allowing existing data to be read, backed up, and exported without lock-in. Registration does not collect database contents, queries, documents, or ongoing usage telemetry, and signed leases verify offline. Registered users may run Base locally or on self-controlled remote and cloud servers for personal or internal organizational use; offering Zeta4G to third parties as SaaS, hosting, or a managed service requires separate written permission.

## Base-Only Public Scope, the Pantry Ecosystem, and Official Wikis

As of December 26, 2026, only the single-node **`Base` edition** is publicly released via Homebrew. The `HA` and `GX` cluster editions are not publicly released, and the official Homebrew Tap Wiki explicitly scopes its documentation to Base alone.

For AI coding agent workflows, it is important to distinguish **general MCP clients** from **Pantry's supported hosts**. `zeta4g-mcp` is a standard MCP bridge (local stdio or remote HTTPS `/oauth/mcp`) that can serve general MCP clients such as Codex, Claude Code, or Google Antigravity. By contrast, **`Zeta4G Pantry`** (`0.3.0-beta.12`) in [`zeta4lab/zeta4g-plugins`](https://github.com/zeta4lab/zeta4g-plugins)—which adds per-checkout checkpoints, lifecycle hooks, prompt optimization, and verified handoffs—officially supports **Codex CLI** ([`v0.3.0-beta.12`](https://github.com/zeta4lab/zeta4g-plugins/releases/tag/v0.3.0-beta.12)) and **Claude Code** ([`zeta4g-pantry--v0.3.0-beta.12`](https://github.com/zeta4lab/zeta4g-plugins/releases/tag/zeta4g-pantry--v0.3.0-beta.12)) only, and is not a ChatGPT or Antigravity (`agy`) plugin.

The remaining three parts of this special issue cover the Base `v1.6.0` architecture, footprint, driver compatibility, and Base-only release scope (Part 2), a safe test-home quickstart, licensing, and GraphRAG indexing walkthrough (Part 3), and a technical look at Pantry `0.3.0-beta.12`'s cross-device account approval, autosave, and prompt optimization workflows (Part 4). For complete command references and troubleshooting runbooks, consult the [Zeta4G Homebrew Tap Wiki](https://github.com/zeta4lab/homebrew-tap/wiki) and the [Zeta4G Pantry Plugins Wiki](https://github.com/zeta4lab/zeta4g-plugins/wiki).

## Notes on Data

- All technical details in this update are drawn strictly from public releases (`zeta4lab/homebrew-tap` `v1.3.0`–`v1.6.0`, `zeta4lab/zeta4g-plugins` `0.3.0-beta.12`, `zeta4lab/zeta4g-driver` `v0.2.0`), `Formula/zeta4g.rb`, official READMEs, the public Base and Pantry wikis, and `license.zeta4.net` as verified on December 26, 2026.
- The 3,897 strict openCypher TCK pass record is attributed strictly to the Linux ARM64 packages in the `v1.3.0` (December 21, 2026) release notes; `v1.6.0` release notes do not publish a separate TCK re-run count.
- Live integration evidence for `zeta4g-driver` `0.2.0` is bound to official Linux ARM64 Base `1.5.0`, not a full Base `1.6.0` interoperability claim or other platforms.
- The `HA` and `GX` cluster editions are not publicly released, and no public release dates, specifications, or pricing have been announced for them.

## Update Log

- 2026-12-22: Added the official English and Korean Zeta4G YouTube Shorts intro videos from `@zeta4lab`.
- 2026-12-26: Updated for Zeta4G Base `v1.6.0` (summarizing `v1.3.1`–`v1.6.0` and `v1.6.0` archive sizes), Pantry `0.3.0-beta.12` (Codex and Claude Code), `zeta4g-driver` `0.2.0` (Base `1.5.0` evidence scope), `zeta4g-tools` archival status, and official Base and Pantry wiki links while distinguishing historical `v1.3.0` TCK evidence from `v1.6.0`.

## Sources

- [Zeta4G Homebrew Tap Wiki](https://github.com/zeta4lab/homebrew-tap/wiki)
- [Zeta4G Pantry Plugins Wiki](https://github.com/zeta4lab/zeta4g-plugins/wiki)
- [Zeta4G Base v1.6.0 Release Notes and Signed Manifest](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.6.0)
- [Zeta4G Base v1.5.0 Release Notes](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.5.0)
- [Zeta4G Base v1.4.0 Release Notes](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.4.0)
- [Zeta4G Base v1.3.3 Release Notes](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.3)
- [Zeta4G Base v1.3.2 Release Notes](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.2)
- [Zeta4G Base v1.3.1 Release Notes](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.1)
- [Zeta4G Base v1.3.0 Release Notes (Initial Multi-Platform Launch & Linux ARM64 TCK Record)](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.0)
- [zeta4lab/homebrew-tap — GitHub Repository](https://github.com/zeta4lab/homebrew-tap)
- [Homebrew Formula (`Formula/zeta4g.rb`)](https://github.com/zeta4lab/homebrew-tap/blob/main/Formula/zeta4g.rb)
- [Zeta4G Pantry v0.3.0-beta.12 (Codex Release)](https://github.com/zeta4lab/zeta4g-plugins/releases/tag/v0.3.0-beta.12)
- [Zeta4G Pantry zeta4g-pantry--v0.3.0-beta.12 (Claude Code Release)](https://github.com/zeta4lab/zeta4g-plugins/releases/tag/zeta4g-pantry--v0.3.0-beta.12)
- [Zeta4G Driver v0.2.0 Release Notes (`zeta4lab/zeta4g-driver`)](https://github.com/zeta4lab/zeta4g-driver/releases/tag/v0.2.0)
- [zeta4g-driver 0.2.0 — crates.io](https://crates.io/crates/zeta4g-driver/0.2.0)
- [zeta4lab/zeta4g-tools — Archived 0.30.0 Historical Snapshot](https://github.com/zeta4lab/zeta4g-tools)
- [Zeta4G Base Edition Installation & Subscription Guide](https://license.zeta4.net/base/en/)
- [Zeta4G Registered Use License 1.3](https://github.com/zeta4lab/homebrew-tap/blob/main/licenses/Registered-Use-1.3.txt)
- [Still re-explaining yesterday's decisions? | Zeta4G #Shorts — Official Zeta4Lab YouTube](https://www.youtube.com/shorts/DUCXGlKG7cA)
- [어제 정한 걸 오늘 또 설명하나요? | Zeta4G #Shorts — Official Zeta4Lab YouTube](https://www.youtube.com/shorts/eHxZfTOZGOA)
- [Official Zeta4Lab YouTube Channel (`@zeta4lab`)](https://www.youtube.com/@zeta4lab)
- [Zeta4Lab Official Website](https://zeta4.net)

---

This article was drafted with AI from public sources and reviewed by the editor before publication. Please verify the linked primary sources before making important decisions.
