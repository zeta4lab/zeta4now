---
title: "A Rust Graph Database in One Brew Command: Zeta4G Base v1.3.0 Arrives on Homebrew"
slug: 2026-12-22-zeta4g-base-homebrew-launch
topic: zeta4
lang: en
published_at: 2026-12-22T09:00:00+09:00
updated_at: 2026-12-22T11:30:00+09:00
summary: "Zeta4Lab has released Zeta4G Base Edition (v1.3.0) through its official Homebrew Tap. This cover story examines the five-binary native Rust package, strict 3,897-scenario openCypher TCK verification, the 365-day card-free trial, the HA and GX editions currently under verification, and how the Zeta4G Pantry plugin extends Base into Codex workflows."
tags:
  - Zeta4G
  - Homebrew
  - Rust
  - graph-database
  - GraphRAG
  - MCP
  - openCypher
generated_by: gemini
model: gemini-4-neon
series:
  slug: zeta4g-base-launch
  part: 1
  label: "Cover Story · Part 1"
  in_feed: true
---

# A Rust Graph Database in One Brew Command: Zeta4G Base v1.3.0 Arrives on Homebrew

## Zeta4G Base on Homebrew at a Glance

Zeta4Lab has released the single-node `Base` edition of `Zeta4G`, its Rust-based property graph database, through the official Homebrew Tap ([`zeta4lab/homebrew-tap`](https://github.com/zeta4lab/homebrew-tap)). With the latest [v1.3.0 release](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.0) published on December 21, 2026, developers on Apple Silicon macOS, Linux ARM64, and Linux x86_64 can run `brew install zeta4lab/tap/zeta4g` to install five native binaries at once: the database server (`zeta4gd`), unified CLI (`z4g`), MCP bridge (`zeta4g-mcp`), RAG/GraphRAG document indexer (`zeta4g-index`), and optional Rust OAuth server (`zeta4g-auth`).

Zeta4 Now is also operated by Zeta4Lab; this special issue compiles verifiable specifications, signed release manifests, and public license documentation from Zeta4Lab's public repositories and product portals. This Homebrew launch covers the single-node `Base` edition. The high-availability Raft cluster edition (`HA`), the distributed graph computing edition (`GX`), and official Docker images are currently under verification and are not included in this Homebrew distribution.

![Isometric architectural editorial illustration depicting a glowing emerald crystalline graph core connecting five modular tools to Apple Silicon and Linux workstations](./2026-12-22-zeta4g-base-homebrew-launch/hero-launch.webp)

*Photo: Zeta4 Now (AI-generated image) · Source: https://now.zeta4.net · License: Zeta4 Now Original*

| Category | Zeta4G Base v1.3.0 Specification |
|---|---|
| Distribution | Official Homebrew Tap (`brew install zeta4lab/tap/zeta4g`) |
| Supported platforms | Apple Silicon macOS (ARM64), Linux ARM64, Linux x86_64 (Intel Macs unsupported) |
| Bundled binaries (5) | `zeta4gd` (Base server), `z4g` (unified CLI), `zeta4g-mcp` (MCP bridge), `zeta4g-index` (RAG/GraphRAG indexer), `zeta4g-auth` (optional OAuth server) |
| Core engine | Property graph + Tantivy BM25 full-text + HNSW vector search + ontology + openCypher |
| Verification | All 3,897 official openCypher TCK strict-mode scenarios passed on Linux ARM64 release artifacts; native `1.2.1 -> 1.3.0` upgrade checks passed on all three platforms |
| Trial & license | `Registered Use License 1.3`, 365-day card-free trial via Polar, optional subscription at US$5 or ₩7,000 per device/month, recovery mode (read/backup/export) after expiry |
| Upcoming editions | `HA` (3+ node Raft cluster) and `GX` (distributed Pregel/BSP computing) currently under verification |
| Agent ecosystem | `Zeta4G Pantry` (`0.3.0-beta.2`) Codex plugin for persistent project memory via [`zeta4lab/zeta4g-plugins`](https://github.com/zeta4lab/zeta4g-plugins) |

## Watch the Official Zeta4G Intro Short

The official Zeta4Lab YouTube channel ([`@zeta4lab`](https://www.youtube.com/@zeta4lab)) has published both English and Korean intro Shorts summarizing Zeta4G Base's core pitch—running a local graph database on Apple Silicon or Linux so coding agents retain yesterday's decisions instead of re-explaining them every session, paired with Homebrew installation and the 365-day card-free trial. A [Korean intro Short](https://www.youtube.com/shorts/eHxZfTOZGOA) is also available on the same channel.

[Still re-explaining yesterday's decisions? | Zeta4G #Shorts — Official Zeta4Lab YouTube](https://www.youtube.com/shorts/DUCXGlKG7cA)

## Five Native Rust Binaries in One Lightweight Package

Setting up retrieval-augmented generation (RAG), GraphRAG, or persistent memory for AI coding agents on a developer workstation usually requires assembling a fragile stack: a graph database, a full-text search engine, a vector store, a chunking and ingestion pipeline, and an MCP gateway—often spread across multiple runtimes and containers.

As defined in [`Formula/zeta4g.rb`](https://github.com/zeta4lab/homebrew-tap/blob/main/Formula/zeta4g.rb), Zeta4G Base consolidates that stack into five native Rust executables with zero JVM or external runtime dependencies. Across all five compressed `.tar.gz` archives combined, the footprint is 31.03 MiB on macOS ARM64, 33.01 MiB on Linux ARM64, and 35.53 MiB on Linux x86_64.

```mermaid
flowchart LR
  Brew["Homebrew Tap\nzeta4lab/tap/zeta4g"] --> Bin1["zeta4gd\nSingle-node graph, full-text, vector server"]
  Brew --> Bin2["z4g\nUnified CLI, Cypher shell, enrollment"]
  Brew --> Bin3["zeta4g-index\nDocument ingestion & GraphRAG indexer"]
  Brew --> Bin4["zeta4g-mcp\nMCP bridge for AI agents"]
  Brew --> Bin5["zeta4g-auth\nOptional Rust OAuth server"]
  Bin2 --> Bin1
  Bin3 -->|"gRPC ingest"| Bin1
  Bin4 -->|"HTTP / OAuth"| Bin1
  Bin5 -->|"Token issue & introspect"| Bin4
```

The recent sequence of Homebrew releases shows steady refinement around real-world developer and AI agent workflows. Release [v1.1.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.1.0) introduced read-only MCP lookup for active memories linked to a pull request within existing project visibility grants. Release [v1.2.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.2.0) bundled the optional `zeta4g-auth` Rust OAuth server supporting browser and SSH loopback login for remote CLI memory access. Patch [v1.2.1](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.2.1) hardened remote memory sign-in flows for Codex, Claude Code, and Google Antigravity while keeping first-time clients read-only by default unless write access is requested and approved. Release [v1.3.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.0) completed native install and upgrade checks from `1.2.1` across all three supported platforms.

## 3,897 Strict openCypher TCK Scenarios and Signed Supply-Chain Artifacts

Query standard compliance and release integrity sit at the core of the Homebrew rollout. According to the `v1.3.0` release notes, the Linux ARM64 Base and CLI packages passed all 3,897 official [openCypher](https://opencypher.org/) Technology Compatibility Kit (TCK) scenarios in strict mode alongside Base protocol checks. The server exposes the Neo4j-compatible Bolt wire protocol as well as HTTP/HTTPS and gRPC surfaces, while the client CLI and protocol contracts are published separately under Apache-2.0 in [`zeta4lab/zeta4g-tools`](https://github.com/zeta4lab/zeta4g-tools).

Every Homebrew release ships with verifiable supply-chain evidence: SHA-256 checksums (`checksums-1.3.0.sha256`), a signed release manifest (`release-manifest.json` and `release-manifest.signature`), the pinned public verification key (`production-release-signing-v2.pub`), a CycloneDX software bill of materials (`zeta4g-1.3.0-sbom.cdx.json`), a license BOM (`zeta4g-1.3.0-license-bom.json`), and third-party notices (`zeta4g-1.3.0-NOTICE`). The Homebrew Formula itself is generated directly from the signed manifest rather than hand-edited.

## 365-Day Card-Free Trial and Zero-Lock-In Recovery Mode

Zeta4G Base distributes under `Registered Use License 1.3`, designed to lower friction for individual developers and internal engineering teams while restricting third-party hosted resale. As documented on the [Zeta4G Base English guide](https://license.zeta4.net/base/en/) and the [Registered Use License 1.3 text](https://github.com/zeta4lab/homebrew-tap/blob/main/licenses/Registered-Use-1.3.txt), completing email verification via `z4g setup` starts a **365-day trial per device with no credit card required**. If no payment method is added, the trial expires without any charge.

Users who choose to continue after the trial can subscribe optionally through Polar at **US$5 or ₩7,000 per device per month** in the currency selected at enrollment. Crucially, if both trial and paid access expire, the server enters a **recovery mode** that still allows reading, backing up, and exporting all existing data—preventing database lock-in. Registration never collects database contents, queries, documents, or ongoing usage telemetry, and signed licenses can be verified offline. Registered users may run Base locally or on self-controlled remote and cloud servers for personal or internal organizational use; offering Zeta4G to third parties as SaaS, hosting, or a managed service requires separate written permission.

## The Verification Roadmap for HA and GX, Plus the Pantry Ecosystem

Publishing `Base` on Homebrew establishes the single-node entry point for a broader three-edition product family. Zeta4G's `Base` (single node), `HA` (3+ node Raft cluster with replication, leader election, snapshots, and dynamic membership), and `GX` (distributed Pregel/BSP graph computing on top of HA) share the same core engine, openCypher executor, wire protocols, and unified `z4g` CLI. While `HA` and `GX` are currently under verification and not part of this Homebrew release, applications and RAG pipelines built on `Base` today target the same protocol and query surface.

At the same time, [`zeta4lab/zeta4g-plugins`](https://github.com/zeta4lab/zeta4g-plugins) demonstrates an immediate everyday use case for Base: **`Zeta4G Pantry`** (`0.3.0-beta.2`), a Codex CLI plugin that pairs local session checkpoints with verified, project-scoped personal memory stored in Zeta4G via MCP. The remaining three parts of this special issue explore the single-transaction engine architecture and HA/GX verification roadmap (Part 2), a step-by-step Homebrew installation, licensing, and GraphRAG indexing walkthrough (Part 3), and a technical breakdown of Zeta4G Pantry's hooks, skills, and OAuth security model (Part 4).

## Notes on Data

- All technical capabilities, binary inventory, and license terms in this article are drawn strictly from public Zeta4Lab repositories (`zeta4lab/homebrew-tap`, `zeta4lab/zeta4g-tools`, `zeta4lab/zeta4g-plugins`) and public documentation (`license.zeta4.net`, `zeta4.net`).
- The 3,897 strict openCypher TCK verification result is bound to the Linux ARM64 release artifacts in the `v1.3.0` release notes; all three platforms (macOS ARM64, Linux ARM64, Linux x86_64) passed native install and upgrade checks from `1.2.1`.
- The `HA` and `GX` editions and official Docker images are currently under verification, and no public release dates or pricing terms have been announced for them yet.

## Update Log

- 2026-12-22: Added the official English and Korean Zeta4G YouTube Shorts intro videos from `@zeta4lab`.

## Sources

- [Still re-explaining yesterday's decisions? | Zeta4G #Shorts — Official Zeta4Lab YouTube](https://www.youtube.com/shorts/DUCXGlKG7cA)
- [어제 정한 걸 오늘 또 설명하나요? | Zeta4G #Shorts — Official Zeta4Lab YouTube](https://www.youtube.com/shorts/eHxZfTOZGOA)
- [Official Zeta4Lab YouTube Channel (`@zeta4lab`)](https://www.youtube.com/@zeta4lab)
- [zeta4lab/homebrew-tap — GitHub Repository](https://github.com/zeta4lab/homebrew-tap)
- [Zeta4G Base v1.3.0 Release Notes and Signed Manifest](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.0)
- [Zeta4G Base v1.2.1 Release Notes](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.2.1)
- [Zeta4G Base v1.2.0 Release Notes](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.2.0)
- [Zeta4G Base v1.1.0 Release Notes](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.1.0)
- [Homebrew Formula (`Formula/zeta4g.rb`)](https://github.com/zeta4lab/homebrew-tap/blob/main/Formula/zeta4g.rb)
- [Zeta4G Base Edition Installation & Subscription Guide](https://license.zeta4.net/base/en/)
- [Zeta4G Registered Use License 1.3](https://github.com/zeta4lab/homebrew-tap/blob/main/licenses/Registered-Use-1.3.txt)
- [zeta4lab/zeta4g-tools — Apache-2.0 Client CLI and Protocol Contracts](https://github.com/zeta4lab/zeta4g-tools)
- [zeta4lab/zeta4g-plugins — Zeta4G Pantry Plugin Repository](https://github.com/zeta4lab/zeta4g-plugins)
- [Zeta4Lab Official Website](https://zeta4.net)

---

This article was drafted with AI from public sources and reviewed by the editor before publication. Please verify the linked primary sources before making important decisions.
