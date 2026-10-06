# AGENTS.md and Honor Code and Peer-Review Pledge

The AGENTS.md content below follows the course's [AGENTS example](https://reactive.eecs.umich.edu/asns/AGENTS), with platform targets selected for DreamLog's native iOS client and Python backend.

## AGENTS.md content

### Execution & Scope

- Keep code flat, functional, concise, idiomatic, and fast; avoid enterprise layers, dependency injection, DTO/ORM wrappers, and single-use abstractions.
- State assumptions and alternatives. Explain simpler structural options; preserve agreed choices and recap unresolved issues.
- Communicate actionable changes briefly. Correct typos quietly and avoid cosmetic diffs.
- Map invariants, edge cases, and dependencies; review before coding and delivery. Simplify unnecessary complexity.
- Work within assigned files and direct compilation dependencies. Report adjacent problems without editing them.

### Environment & Tooling

- Deploy the backend directly on Ubuntu; local development may differ. Never introduce Docker or containers.
- DreamLog targets Swift 6.2+, iOS 26+, and Python 3.12+.

### Universal Language Compliance

- Prefer expressions and direct assignments; use Swift Result where appropriate.
- Use native structured concurrency and event streams.
- Prefer immutable/reactive state and atomic upserts; avoid delete-and-reinsert updates.
- In Rust work, consume collections when no subsequent use requires borrowing.

### Style & Documentation

- Name elements for domain purpose; follow existing style and noun-based Swift naming.
- Explain algorithmic intent rather than syntax. Preserve existing comments, including when related code is removed.

## Honor Code and Peer-Review Pledge

Honor Code and Peer-Review Pledge:
    
We, the undersigned, [ HAVE ] received aid from one or more 
LLMs or automated coding assistants on this submitted work. If we 
received aid, the specific tools used were (specify models and versions):
[**GPT-6.1-Sol** and **Claude**]. Regardless of assistance, we fully understand 
and can defend all code and design choices within this submission. We 
further stipulate that we have peer reviewed every file in the submitted
project code base and confirm that every team member understands the 
execution paths of their assigned modules. We have not concealed any 
violations of the Honor Code.
    
Signed: Danqi Hu  
Date: 2026-10-5

Signed: Liangzhao Chen  
Date: 2026-10-5

Signed: Yushan Wei  
Date: 2026-10-5

Signed: Zimo Zhu  
Date: 2026-10-5

Signed: Zhe Nie  
Date: 2026-10-5
