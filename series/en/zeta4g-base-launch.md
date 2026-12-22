---
slug: zeta4g-base-launch
lang: en
title: "Zeta4G Base on Homebrew: Property Graphs, GraphRAG, and Agent Memory on Your Device"
subtitle: "Zeta4Lab Product Special Issue · 4 Parts Completed"
summary: "Zeta4Lab has released Zeta4G Base Edition (v1.3.0) through its official Homebrew Tap. Across four parts, this special issue covers the five-binary Homebrew package, the unified single-transaction graph-and-RAG engine alongside the HA and GX editions currently under verification, a hands-on setup and licensing guide with a 365-day card-free trial, and the Zeta4G Pantry plugin for Codex agent memory."
kind: special
status: completed
topic: zeta4
planned_parts: 4
started_at: 2026-12-22T09:00:00+09:00
updated_at: 2026-12-22T11:30:00+09:00
cover: ./zeta4g-base-launch/cover.webp
cover_alt: "Editorial cover illustration of glowing emerald and mint three-dimensional knowledge graph nodes floating above a minimalist laptop silhouette"
cover_credit: "Photo: Zeta4 Now (AI-generated image) · Source: https://now.zeta4.net · License: Zeta4 Now Original"
---

Zeta4Lab has released the single-node `Base` edition of `Zeta4G`, its Rust-based graph database, via the official Homebrew Tap (`zeta4lab/homebrew-tap`, currently at `v1.3.0`). Developers on Apple Silicon macOS, Linux ARM64, and Linux x86_64 can now install five native binaries—the `zeta4gd` server, unified `z4g` CLI, `zeta4g-mcp` bridge, `zeta4g-index` RAG/GraphRAG indexer, and optional `zeta4g-auth` OAuth server—with a single `brew install zeta4lab/tap/zeta4g` command.

Zeta4G combines a property graph, Tantivy-backed BM25 full-text search, HNSW vector search, and ontology modeling inside a single atomic `redb` transaction. Its three editions—single-node `Base`, 3+ node Raft-clustered `HA`, and distributed Pregel/BSP `GX`—share one core engine and wire protocol surface. While `Base` is now publicly available on Homebrew, `HA` and `GX` remain under verification for cluster replication, failover, and distributed graph execution.

Across four parts, this special issue walks through the `Base v1.3.0` Homebrew launch and release verification (Part 1), the single-transaction engine architecture and the HA/GX roadmap currently under verification (Part 2), a step-by-step installation, 365-day card-free trial, licensing, and GraphRAG indexing guide (Part 3), and an inside look at `Zeta4G Pantry` (`0.3.0-beta.2`) from `zeta4lab/zeta4g-plugins` for verifiable AI coding agent memory and session handoffs in Codex (Part 4). Parts 1 and 4 also include the official [English intro Short](https://www.youtube.com/shorts/DUCXGlKG7cA) and [Korean intro Short](https://www.youtube.com/shorts/eHxZfTOZGOA) published on the official Zeta4Lab YouTube channel ([`@zeta4lab`](https://www.youtube.com/@zeta4lab)).
