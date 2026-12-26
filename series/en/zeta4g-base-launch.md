---
slug: zeta4g-base-launch
lang: en
title: "Zeta4G Base on Homebrew: Property Graphs, GraphRAG, and Agent Memory on Your Device"
subtitle: "Zeta4Lab Product Special Issue · 4 Parts Completed"
summary: "Zeta4Lab distributes its single-node Rust graph database, Zeta4G Base, through its official Homebrew Tap—evolving from the initial v1.3.0 launch to v1.6.0 as of December 26, 2026. Across four parts, this updated special issue covers the five-binary package, single-snapshot architecture and Base-only release scope, a safe test-home quickstart with a 365-day card-free trial, Zeta4G Pantry 0.3.0-beta.12 for Codex and Claude Code, and the official Base and Pantry wikis."
kind: special
status: completed
topic: zeta4
planned_parts: 4
started_at: 2026-12-22T09:00:00+09:00
updated_at: 2026-12-26T13:30:00+09:00
cover: ./zeta4g-base-launch/cover.webp
cover_alt: "Editorial cover illustration of glowing emerald and mint three-dimensional knowledge graph nodes floating above a minimalist laptop silhouette"
cover_credit: "Photo: Zeta4 Now (AI-generated image) · Source: https://now.zeta4.net · License: Zeta4 Now Original"
---

Zeta4Lab distributes the single-node `Base` edition of `Zeta4G`, its Rust-based graph database, via the official Homebrew Tap (`zeta4lab/homebrew-tap`). Originally published around the multi-platform `v1.3.0` launch on December 21, 2026, this special issue has been updated for the December 26, 2026 public releases: **Zeta4G Base `v1.6.0`**, **Zeta4G Pantry `0.3.0-beta.12`**, and the official public wikis. Developers on Apple Silicon macOS, Linux ARM64, and Linux x86_64 can install five native binaries—the `zeta4gd` server, unified `z4g` CLI, `zeta4g-mcp` bridge, `zeta4g-index` RAG/GraphRAG indexer, and optional `zeta4g-auth` OAuth server—with a single `brew install zeta4lab/tap/zeta4g` command (Intel Macs are unsupported).

Zeta4G Base combines a property graph, OpenCypher over HTTP and Bolt, gRPC administration, shared and per-database ontology management, and derived BM25 full-text and HNSW vector indexes queried under a single MVCC snapshot. Only the single-node `Base` edition is publicly released via Homebrew; the `HA` and `GX` cluster editions are not publicly released.

Across four parts, this special issue covers the evolution from `Base v1.3.0` to `v1.6.0` and its verifiable release records (Part 1), the decoupled architecture, package footprint, `zeta4g-driver 0.2.0` compatibility scope, and Base-only public boundaries (Part 2), a safe test-home quickstart, 365-day card-free trial, licensing, and GraphRAG indexing walkthrough (Part 3), and a technical look at `Zeta4G Pantry` (`0.3.0-beta.12`) for both Codex CLI and Claude Code (Part 4). For full command references and operational runbooks, consult the [Zeta4G Homebrew Tap Wiki](https://github.com/zeta4lab/homebrew-tap/wiki) and the [Zeta4G Pantry Plugins Wiki](https://github.com/zeta4lab/zeta4g-plugins/wiki). Parts 1 and 4 also include the official [English intro Short](https://www.youtube.com/shorts/DUCXGlKG7cA) and [Korean intro Short](https://www.youtube.com/shorts/eHxZfTOZGOA) from the official Zeta4Lab YouTube channel ([`@zeta4lab`](https://www.youtube.com/@zeta4lab)).
