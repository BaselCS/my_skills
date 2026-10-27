# EGM Document Standards

Quality standards used by Goldfish reviewers to audit specifications, architectures, and implementation plans.

---

## 1. Feature Specification Standard

A feature specification passes if a competent engineer (or fresh AI session) unfamiliar with the codebase can understand the proposed feature, business motivation, design trade-offs, and confirm all major risks and alternatives have been addressed.

* **The Alternatives Rule (Mandatory)**: Must evaluate alternatives. Fails if proposing a single path without proving other viable designs were considered and rejected with specific reasons (complexity, cost, scalability).
* **Risks & Limits**: Explicitly state constraints, potential failure modes, security implications, scalability limits, and mitigations.
* **Core Requirements**: Problem Statement, Goals & Non-Goals, Proposed Architecture, Alternatives Considered, Risks & Mitigations.

---

## 2. Implementation Readiness Standard

A plan passes if a competent engineer (or fresh AI session) unfamiliar with the codebase can execute the plan and produce correct changes on the first attempt without guessing or making independent design choices.

* **The Zero-Decision Rule (Mandatory)**: Zero architectural or design choices left to the implementer. API routes, schemas, dependencies, error handling must be pre-determined.
* **Phasing & Checkpoints**: Partition work into incremental, testable phases leaving the codebase buildable at each step.
* **Core Requirements**: Target Scope (files created/modified/deleted), Actionable Steps (exact logic & data flow), Test Plan (happy path + edge cases).

---

## 3. Zoom Out Standard (High-Altitude Simplicity)

A design passes if it solves the root problem in the simplest possible way, leverages existing infrastructure, avoids premature optimization or speculative features (YAGNI), and maintains proper abstraction boundaries.

* **Context Sufficiency**: Review fails immediately if overall objective and *why* are not defined.
* **Root Problem Focus**: Solve root causes, not symptoms. Align with repository-level architecture.
* **Simplicity & YAGNI**: Reject speculative abstractions. Avoid premature caching or async queues before bottlenecks are proven.
* **Anti-Weeds**: High-level designs must focus on architecture, interfaces, and contracts—not loop variables or internal helper functions.

---

## 4. Heilmeier Catechism Standard

A project proposal passes if unfamiliar readers understand goals, risks, and value without ambiguity:

* **Objectives**: What is being attempted with zero jargon?
* **State of the Art**: Current practice and its limitations.
* **New Approach**: Why is it novel and why will it succeed?
* **Impact**: Who cares and what difference will it make?
* **Risks & Costs**: Failure modes, compute/headcount costs, timeline, and success metrics.

---

## 5. Re-Implementation Standard

State documentation passes if an engineer can write functionally identical code using *only* the document without guessing.

* **The Zero-Assumption Rule**: Every external contract (APIs, schemas, side effects, error codes, limits) must be explicit.
* **Scope**: Focus on observable behavior and contracts; exclude internal syntax and private helpers.
