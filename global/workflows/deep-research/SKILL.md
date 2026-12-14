---
id: deep-research
name: Deep Research
framework: general
version: 1.0.0
description: Conducts comprehensive, multi-phase deep research using parallel queries, full-source retrieval, triangulation, and structured markdown reporting. Trigger on "deep research", "deep-research", "comprehensive analysis", or "investigate thoroughly".
triggers:
  dependency_contains:
  - core
  file_patterns:
  - '**/*'
conflicts_with: []
tokens_budget: 550
---

# Deep Research Protocol

When invoked on a research topic or question:

## Phase 1: Scope & Deconstruction
1. Clarify the core objective, scope, and constraints.
2. Break the main topic into 3–5 distinct sub-questions.
3. Formulate varied search queries (exact phrases, domain filters, opposing viewpoints).

## Phase 2: Parallel Retrieval
1. Run multiple search queries across independent angles rather than a single lookup.
2. Fetch and read full authoritative sources (official docs, papers, primary sources, repos) instead of relying on snippets alone.
3. Follow relevant citations or references 1–2 levels deep when needed.

## Phase 3: Triangulation & Verification
1. Cross-reference key claims across independent sources.
2. Explicitly record contradictions, version differences, or uncertainty instead of smoothing them over.
3. Assign a confidence level (High / Medium / Low) to major claims.

## Phase 4: Synthesis & Artifacts
Compile a structured report (and optionally write `findings.md` and `sources.md`):
- **Executive Summary**: Direct, concise answer to the core question.
- **Detailed Findings**: Organized by sub-question with inline citations (`[1]`, `[2]`).
- **Contradictions & Gaps**: Open questions or unverified claims.
- **Sources**: Numbered list of URLs, source types, and credibility notes.
