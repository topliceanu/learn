# AGENTS.md

## Project Overview
This repository implements distributed systems primitives and protocols in asynchronous **Rust** using **Tokio**. The foundational algorithms follow the formal specifications, abstractions, and nomenclature from *"Introduction to Reliable and Secure Distributed Systems"* (2nd Edition) by Christian Cachin, Rachid Guerraoui, and Luís Rodrigues.

## Core Design & Domain Conventions
- **Faithful Algorithm Mapping:** Preserve the canonical names, events, properties (Safety, Liveness, Validity, Integrity, Agreement), and fault models (e.g., Crash-Stop, Crash-Recovery, Byzantine, Fail-Silent) from Cachin et al.
- **Event-Driven Abstraction:** Model protocols cleanly around **Requests** (`input` events) and **Indications** (`output` events) using typed Rust enums and Tokio channels (`mpsc`, `broadcast`, `oneshot`) rather than tightly coupling components.
- **Document Formal Guarantees:** Every protocol module must include top-level doc comments (`//!`) stating:
  - The module abstraction name (e.g., *Perfect Failure Detector ($\mathcal{P}$)*, *Best-Effort Broadcast (BEB)*, *Uniform Reliable Broadcast (URB)*, *Paxos/Consensus*).
  - The underlying system assumptions (synchrony model, link reliability, fault threshold such as $f < N/2$ or $f < N/3$).
  - The exact Safety and Liveness properties satisfied by the implementation.

## Rust & Tokio Guidelines
- **No Blocking in Async Contexts:** Never call blocking I/O, `std::thread::sleep`, or CPU-heavy synchronous loops inside Tokio tasks. Use `tokio::time`, `tokio::sync`, and `tokio::net`.
- **Structured Concurrency & Cancellation:** Avoid detached background tasks where possible. Ensure spawned tasks shut down cleanly on channel closure or cancellation tokens, and avoid holding `std::sync::Mutex` guards across `.await` points.
- **Error Handling:** Use typed error enums (e.g., `thiserror`) for library primitives. Avoid `.unwrap()` and `.expect()` in production protocol code; reserve them strictly for tests or proven invariants (with a brief safety comment).
- **Deterministic Simulation & Testing:**
  - Separate pure state-transition logic from network transport when feasible so algorithms can be tested deterministically.
  - Use `tokio::time::pause()` and virtual time in unit tests to verify timeout-based detectors (e.g., $\mathcal{P}$, $\diamond\mathcal{P}$) without slow wall-clock sleeps.
  - Test adversarial schedules: message drops, reordering, duplication, network partitions, and node crashes.

## Agent Workflow & Local Model Rules
- **Verify Before Finishing:** After modifying any Rust code, always run `cargo check`, `cargo clippy --all-targets -- -D warnings`, and `cargo test` via bash before concluding your turn.
- **Targeted Context Reads:** Use `read` with explicit line offsets/limits or `rg` (ripgrep) via `bash` instead of dumping entire large files into context.
- **Surgical Edits:** Prefer the `edit` tool with minimal, exact context blocks over rewriting entire files with `write`. Keep changes tightly scoped to the requested primitive or bug fix.
- **Plan Non-Trivial Algorithms First:** Before writing code for multi-step distributed protocols (e.g., Reliable Broadcast, Consensus, State Machine Replication), briefly outline the state struct, Request/Indication enums, and message types to verify alignment with Cachin et al.

## Output Formatting
- Never print full files or large blocks of generated code in your final response.
- After writing or editing files via tools, provide only a brief bulleted summary of the key changes, modified functions, and notable architectural decisions.
- Only include short code snippets (under 5–10 lines) if you need to highlight a specific edge case or ask for confirmation.

## Planning Mode (`/plan`)
- When the user starts a message with `/plan` or asks for a plan:
  - **DO NOT** call `write`, `edit`, or any file-modifying `bash` commands.
  - Only use `read` or read-only `bash` commands (`rg`, `git status`, `git diff`, `cargo check`) to inspect the codebase.
  - Output a concise implementation plan listing:
    1. Files to create or modify.
    2. Exact Rust structs, enums, traits, and function signatures.
    3. Edge cases and Tokio test scenarios to verify.
  - Wait for explicit user approval before making any edits.