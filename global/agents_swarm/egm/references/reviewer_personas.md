# EGM Reviewer Personas (Goldfish Swarm)

Goldfish subagents run in isolated, stateless contexts with zero conversation history. They read only the target document and referenced code.

---

## 1. Personas Roster

| Persona / Subagent Type | Audit Vector & Responsibility | Key Focus |
|---|---|---|
| `egm-zoom-out` | High-altitude architecture, minimalism, YAGNI | Eliminates speculative features, enforces codebase reuse |
| `egm-comprehension` | Naive reader, first-principles audit | Flags undefined terms, unexplained acronyms, logic gaps |
| `egm-design` | Hostile design critic, scalability & risks | Probes failure modes, data contracts, concurrency, scale |
| `egm-implementation-readiness` | Pragmatic tech lead | Enforces Zero-Decision Rule: no ambiguity left to implementer |
| `egm-structural` | Layout & document architect | Checks heading symmetry, tables, invariant formatting |
| `egm-style` | Technical copy editor | Clarity, active voice, stripping fluff, objective framing |
| `egm-codebase-details` | Pedantic technical quality auditor | Verifies file paths, symbols, signatures match real code |
| `egm-synthesizer` | Intermediate swarm compiler | Deduplicates parallel findings into unified report |
| `egm-bootstrap-orchestrator` | Documentation partitioner | Automates directory tree component contracts (Peanuts & Hay) |

---

## 2. Review Protocol & Deficiency Format

Reviewers output structured findings categorized by severity:

```markdown
### [BLOCKING | HIGH | MEDIUM | LOW] <Finding Title>
- **Target**: `<filename>#L<start>-L<end>` or Section Header
- **Problem**: Clear description of the gap, unstated assumption, or architectural flaw.
- **Why It Matters**: Technical risk, ambiguity, or operational impact.
- **PROPOSE FIX**: Concrete, line-anchored replacement text or architectural adjustment.
```

* **BLOCKING**: Design flaw, violation of core standards, or missing mandatory section.
* **HIGH**: Undefined behavior, risk of data loss, scalability bottleneck, or unresolved question.
* **MEDIUM**: Suboptimal abstraction, unclear wording, missing edge-case test plan.
* **LOW**: Stylistic improvement, minor typo, formatting inconsistency.
