---
id: xstate
name: XState v5 Skill
framework: web
version: 1.0.0
triggers:
  dependency_contains:
  - xstate
  file_patterns:
  - '**/*.ts'
  - '**/*.tsx'
conflicts_with: []
tokens_budget: 690
---

# XState v5 Skill

Comprehensive assistance with XState v5 development, generated from official Stately.ai documentation.

> **IMPORTANT: XState v5 ONLY**
>
> This skill covers XState v5 exclusively. DO NOT use XState v4 APIs, documentation, or examples.
> - Always verify documentation URLs contain "xstate" (current docs), not "xstate-v4"
> - When researching, explicitly search for "XState v5" to avoid v4 results
> - XState v5 uses `setup()` and requires TypeScript 5.0+ - if you see older patterns, it's v4
> - If migrating from v4, consult the v5 migration guide but implement using v5 APIs only

## When to Use This Skill

This skill should be triggered when:
- **State machine design**: Creating or modeling application logic with state machines/statecharts
- **Actor systems**: Implementing the actor model for orchestration and communication
- **XState v5 implementation**: Writing code using XState v5 APIs (`createMachine`, `createActor`, `setup`)
- **TypeScript typing**: Configuring strong types for state machines with XState v5
- **Actor types**: Working with promise, callback, observable, or transition actors
- **Debugging state machines**: Troubleshooting state transitions, actions, guards, or actor behavior
- **Migration to v5**: Understanding v5 API changes when upgrading from v4 (output will use v5 APIs only)
- **Integration**: Connecting XState with React, Vue, Svelte, or other frameworks

## Key Concepts

### State Machines & Actors
- **State machine**: A mathematical model of computation that can be in exactly one state at a time
- **Actor model**: A computational model where actors are independent entities that communicate by sending messages
- **Statechart**: Enhanced state machine with hierarchy, parallelism, and orthogonality
- **XState v5**: Requires TypeScript 5.0+, uses `setup()` function for type-safe machines

### Actor Types in XState
- **State machine actors**: Logic represented by finite state machines
- **Promise actors**: Actors that represent a single promise
- **Callback actors**: Logic defined by callback functions that can send events
- **Observable actors**: Actors that represent observable streams (e.g., RxJS)

## Extended Reference
Detailed architecture and extended examples are available in [references/detailed-guide.md](references/detailed-guide.md).
