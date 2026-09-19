---
id: swarm-orchestration
name: Swarm Orchestration & Multi-Agent Coordination
framework: general
version: 1.0.0
triggers:
  dependency_contains:
  - core
  file_patterns:
  - '**/*'
conflicts_with: []
tokens_budget: 492
---

# Swarm Orchestration & Multi-Agent Coordination

Comprehensive multi-agent swarm orchestration incorporating mesh, hierarchical, and adaptive topologies, neural routing, hive-mind consensus, SPARC lifecycle management, and stream chaining.

## Architecture Patterns

### 1. Swarm Topologies
- **Hierarchical (Leader/Worker)**: Central orchestrator dispatches sub-tasks to specialized domain agents, aggregates findings, and validates results.
- **Mesh / Peer-to-Peer**: Agents communicate directly via broadcast or targeted messaging channels with decentralized decision making.
- **Adaptive / Reactive**: Dynamically spin up or teardown agents based on runtime task complexity and failure recovery triggers.

### 2. Hive-Mind Consensus & Memory Sharing
- Shared state vector store and blackboard architecture.
- Quorum-based voting and truth-scoring before merging code changes or state updates.

### 3. SPARC Lifecycle Integration
1. **Specification**: Lead agent parses user requirements and constructs formal behavioral constraints.
2. **Pseudocode**: Design agent outlines interface contracts and algorithmic workflows.
3. **Architecture**: System architect assigns file boundaries and data contracts.
4. **Refinement**: Builder agents implement components in isolated branches or contexts.
5. **Completion**: Verification agent runs test harness, linting, and quality checks.

### 4. Stream Chaining & Pipelines
- Asynchronous stream pipelines passing structured event payloads between agent nodes with backpressure control.
