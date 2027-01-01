---
title: "Zeta4G Base v1.11.0 on Homebrew improves repeated reads and adds agent work records"
slug: 2026-12-22-zeta4g-base-homebrew-launch
topic: zeta4
lang: en
published_at: 2026-12-22T09:00:00+09:00
updated_at: 2027-01-01T15:11:29+09:00
summary: "Zeta4G Base v1.11.0 reduces memory growth during repeated reads and keeps readiness checks consistent during audit writes. A separate CLI permission lets personal accounts submit agent work records."
tags:
  - Zeta4G
  - Homebrew
  - Rust
  - graph-database
  - GraphRAG
  - MCP
  - openCypher
generated_by: codex
model: gpt-6
series:
  slug: zeta4g-base-launch
  part: 1
  label: "Cover Story · Part 1"
  in_feed: true
---

# Zeta4G Base v1.11.0 on Homebrew improves repeated reads and adds agent work records

## What happens on repeated reads

A service that opens the same graph for every document view has two memory costs to watch. One is the cost of a single query. The other is the memory still in use an hour later. [Zeta4G Base v1.11.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.11.0) releases timestamps that completed reads no longer need and verifies node audit records one at a time.

A readiness probe could previously read an audit chain just before an append and then compare it with the head just after the append. Even a healthy server could fail that test. The probe now reads both values from the same snapshot.

Zeta4Lab operates both Zeta4 Now and Zeta4G. This feature draws on public releases, signed manifests, installation guides and documentation.

![Isometric architectural editorial illustration depicting a glowing emerald crystalline graph core connecting five modular tools to Apple Silicon and Linux workstations](./2026-12-22-zeta4g-base-homebrew-launch/hero-launch.webp)

*Photo: Zeta4 Now (AI-generated image) · Source: https://now.zeta4.net · License: Zeta4 Now Original*

| Item | Base v1.11.0 |
|---|---|
| Distribution | Official Homebrew Tap only (`brew install zeta4lab/tap/zeta4g`) |
| Supported platforms | Apple Silicon macOS (ARM64), Linux ARM64, Linux x86_64 (Intel Macs unsupported) |
| Bundled binaries (5) | `zeta4gd` (Base server), `z4g` (unified CLI), `zeta4g-mcp` (MCP bridge), `zeta4g-index` (RAG/GraphRAG indexer), `zeta4g-auth` (optional remote OAuth server, bundled since `v1.2.0`, not auto-started) |
| Core capabilities | Property graph + OpenCypher (HTTP `9044` & Bolt `9045`) + gRPC (`9046`) + shared & per-database ontologies + single-MVCC-snapshot BM25 full-text & HNSW vector search |
| Linux ARM64 verification | 3,897 strict openCypher TCK scenarios, 245 HTTP, Bolt and CLI functional checks, 14 extended checks |
| Trial & license | `Registered Use License 1.3`, 365-day card-free trial via Polar, optional US$5 or ₩7,000 per device/month, recovery mode (read/backup/export) after expiry |
| Public edition scope | Single-node `Base` only on Homebrew (`HA` and `GX` cluster editions are not publicly released) |
| Integrations | [Pantry 0.6.2](https://github.com/zeta4lab/zeta4g-plugins/releases/tag/v0.6.2) supports Codex, Claude Code and Antigravity CLI. The Rust Bolt driver is installed separately. |
| Official wikis | [Base Homebrew Tap Wiki](https://github.com/zeta4lab/homebrew-tap/wiki) · [Pantry Plugins Wiki](https://github.com/zeta4lab/zeta4g-plugins/wiki) |

## Watch the Official Zeta4G Intro Short

The official Zeta4Lab YouTube channel ([`@zeta4lab`](https://www.youtube.com/@zeta4lab)) has published both English and Korean intro Shorts summarizing Zeta4G Base's core pitch—running a local graph database on Apple Silicon or Linux so coding agents retain yesterday's decisions instead of re-explaining them every session, paired with Homebrew installation and the 365-day card-free trial. A [Korean intro Short](https://www.youtube.com/shorts/eHxZfTOZGOA) is also available on the same channel.

[Still re-explaining yesterday's decisions? | Zeta4G #Shorts — Official Zeta4Lab YouTube](https://www.youtube.com/shorts/DUCXGlKG7cA)

## The five programs installed by Homebrew

Running `brew install zeta4lab/tap/zeta4g` installs the server, CLI, indexer, MCP bridge and authorization server. Local queries can run without starting the optional OAuth service.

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

[v1.7.1](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.7.1) added algorithms over a selected subgraph. [v1.8.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.8.0) added checks for file and commit references on personal memories. [v1.9.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.9.0) linked projects to approved repositories. [v1.9.1](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.9.1) fixed rollback when a deadline expires before commit and search visibility within a transaction.

[v1.10.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.10.0) added a permission to handle secrets through a personal CLI connection. [v1.11.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.11.0) lets the owner authorize work uploads for specific agents separately. Operators should check that list because a record can include the original prompt.

## What the release checks cover

The [v1.11.0 release notes](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.11.0) report clean installs and upgrades from 1.10.0 on all three platforms. Linux ARM64 passed 3,897 strict openCypher TCK scenarios on the same source. The release server and CLI passed 245 functional checks and 14 extended cases. These checks do not establish a peak for a first query or a long-term memory ceiling.

To check a download, compare its name, byte count and SHA-256 with the platform entry in `release-manifest.json`. Verify the manifest signature with a trusted public key. The separate Rust driver `zeta4g-driver` 0.2.0 reports live compatibility tests against Base 1.5.0 on Linux ARM64.

## The 365-day trial and recovery mode

Zeta4G Base distributes under `Registered Use License 1.3`. As documented on the [Zeta4G Base English guide](https://license.zeta4.net/base/en/) and [Registered Use License 1.3](https://github.com/zeta4lab/homebrew-tap/blob/main/licenses/Registered-Use-1.3.txt), completing email verification through `z4g setup` starts a **365-day trial per device with no credit card required**, ending without any charge if no payment method is added.

Users who opt to continue afterward can subscribe through Polar at **US$5 or ₩7,000 per device per month** in the currency selected at enrollment. If trial and paid access both expire, the server enters **recovery mode**, allowing existing data to be read, backed up, and exported without lock-in. Registration does not collect database contents, queries, documents, or ongoing usage telemetry, and signed leases verify offline. Registered users may run Base locally or on self-controlled remote and cloud servers for personal or internal organizational use; offering Zeta4G to third parties as SaaS, hosting, or a managed service requires separate written permission.

## Where to start

For a new installation, see the platform download table in Part 2 and the separate test home in Part 3. If you already run agent memory, follow the upgrade order in Part 3 and check the permissions described in Part 4.

## Update Log

- 2026-12-22: Added the official English and Korean Zeta4G YouTube Shorts intro videos from `@zeta4lab`.
- 2026-12-26: Updated for Zeta4G Base `v1.6.0` (summarizing `v1.3.1`–`v1.6.0` and `v1.6.0` archive sizes), Pantry `0.3.0-beta.12` (Codex and Claude Code), `zeta4g-driver` `0.2.0` (Base `1.5.0` evidence scope), `zeta4g-tools` archival status, and official Base and Pantry wiki links while distinguishing historical `v1.3.0` TCK evidence from `v1.6.0`.
- 2027-01-01 · Updated repeated reads, work records and package verification for Base v1.11.0.

## Sources

- [Zeta4G Base v1.11.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.11.0)
- [Zeta4G Pantry v0.6.2](https://github.com/zeta4lab/zeta4g-plugins/releases/tag/v0.6.2)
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
