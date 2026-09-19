---
id: agent-memory-store
name: Agent Memory Store & Cognitive Persistence
framework: general
version: 1.0.0
triggers:
  dependency_contains:
  - core
  file_patterns:
  - '**/*'
conflicts_with: []
tokens_budget: 372
---

# Agent Memory Store & Cognitive Persistence

Unified cognitive memory architecture providing fast semantic vector search, long/short-term episodic memory, pattern learning, and cache optimization for autonomous AI agents.

## Core Capabilities

### 1. Vector Search & Semantic Retrieval
- High-dimension embedding indices with cosine similarity and HNSW indexing.
- Context filtering by agent namespace, timestamp, and relevance score threshold (>0.82).

### 2. Memory Patterns & Hierarchy
- **Working Memory**: In-context turn-by-turn state and transient scratchpads.
- **Episodic Memory**: Recorded execution traces, tool call results, and past debugging solutions.
- **Semantic / Procedural Memory**: Reusable domain knowledge, patterns, and established project rules.

### 3. Self-Learning & Optimization
- Online feedback loop: Successful execution paths are weighted up; failed paths trigger negative reinforcement annotations.
- Automatic memory pruning and compaction to reduce context overhead while preserving high-value retrieval targets.
