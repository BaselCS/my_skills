---
id: egm
name: Elephant-Goldfish Model (EGM) Spec-Driven Multi-Agent Swarm
framework: general
version: 1.0.0
triggers:
  dependency_contains:
  - core
  file_patterns:
  - '**/*'
conflicts_with: []
tokens_budget: 1250
---

# Elephant-Goldfish Model (EGM)

Spec-driven development architecture combining a deep-context persistent agent (**The Elephant**) with stateless, zero-context review subagents (**The Goldfish Swarm**) to draft, stress-test, and verify technical designs before writing code.

---

## 1. Core Architecture

* **The Elephant (Persistent Memory)**:
  - Long-context session holding domain knowledge, project history, and user intent.
  - Drives ideation (`/egm-brainstorm`), writes specifications (`/egm-draft`), defends valid choices, and executes repairs (`/egm-resolve`).
* **The Goldfish Swarm (Zero-Context Auditors)**:
  - Subagents spawned in fresh, isolated sessions with zero prior conversation history.
  - Read only the target specification and referenced code to expose blind spots, unstated assumptions, and gaps.
* **Human Architect**: Resolves trade-offs, reviews proposals, and gives final approval before coding.

---

## 2. Feature Lifecycle & Commands

### 1. Ideation (`/egm-brainstorm [topic]`)
- Upstream concept exploration. Turns raw ideas into structured hypotheses.
- Solicits requirements one question at a time.
- Spawns fresh reviewers to challenge concept boundaries.
- Produces `concepts_brief.md` for human approval before drafting.

### 2. Specification Drafting (`/egm-draft`)
- Compiles brief into `design_draft.md` section-by-section.
- Follows the [Design Doc Template](references/design_doc_template.md).
- Pauses after each section for explicit human feedback.
- Approved specifications are committed under `docs/designs/<feature>.md`.

### 3. Adversarial Review (`/egm-review [file]` & `/egm-review-loop`)
- Spawns specialized Goldfish subagents to audit against [Document Standards](references/document_standards.md):
  - **The Alternatives Rule**: Spec fails if only a single path is proposed without evaluating and rejecting alternatives.
  - **The Zero-Decision Rule**: Implementation plan fails if architectural choices are left to the implementer.
  - **Anti-Weeds Altitude**: Enforces high-level interface boundaries over code-level syntax.
- `/egm-review-loop`: Automated multi-stage loop that coordinates review passes, automated fixes, and re-reviews until convergence.

### 4. Resolution (`/egm-resolve [report]`)
- Ingests flat deficiency reports from Goldfish reviewers.
- Automatically patches text for `PROPOSE FIX` items confirmed by user.
- Interactive checkpoints for trade-offs on conflicting findings.

### 5. Repository Contracts (`/egm-bootstrap [path]`)
- Creates and validates hierarchical `README.md` contracts:
  - **Peanuts**: Leaf component contracts (interfaces, invariants, side effects).
  - **Hay**: High-altitude subsystem blueprints rolling up child components.

### 6. Drift Detection (`/egm-drift-report [dir]`)
- Audits source code against approved designs in `docs/designs/` to flag architectural drift and outdated documentation.

---

## 3. Goldfish Swarm Personas

Delegated via subagent tool (`invoke_subagent` in Antigravity, `Agent` in Claude Code, `spawn_agent` in Codex). Full details in [Reviewer Personas](references/reviewer_personas.md).

* `egm-zoom-out`: High-altitude simplicity, YAGNI, standard library reuse, minimalism.
* `egm-comprehension`: Naive reader, flags undefined acronyms, jargon, and logic gaps.
* `egm-design`: Hostile critic probing failure modes, scalability, and data contracts.
* `egm-implementation-readiness`: Pragmatic lead enforcing Zero-Decision Rule for builders.
* `egm-structural`: Layout validator checking heading hierarchy and template compliance.
* `egm-style`: Copy editor enforcing conciseness, active voice, and stripping fluff.
* `egm-codebase-details`: Pedantic auditor verifying spec against real codebase symbols.
* `egm-synthesizer`: Aggregates and deduplicates parallel findings into a unified report.
* `egm-bootstrap-orchestrator`: Subtree partitioner coordinating README contracts.

---

## 4. Execution Constraints

1. **Isolated Context Invariance**: Goldfish audits MUST run in isolated subagents. Reviewing in the main session is not a Goldfish review.
2. **Artifact-First Delivery**: Large specs, briefs, and reports must be saved directly to files (`concepts_brief.md`, `design_draft.md`, `docs/designs/`), NEVER dumped raw in chat.
3. **Design-Only Scope**: During design phases, agents are strictly forbidden from modifying production source files.
4. **One Question at a Time**: In interactive intake, ask exactly one question at a time and await reply.
5. **Contradiction Auditing**: If user requests conflict with earlier decisions, halt and resolve contradiction before modifying files.
