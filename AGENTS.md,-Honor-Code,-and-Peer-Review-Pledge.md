# AGENTS.md and Honor Code and Peer-Review Pledge

The **AGENTS.md content** below is published on this wiki page for DreamLog. It adapts the course's [AGENTS example](https://reactive.eecs.umich.edu/asns/AGENTS) and the [Wiki 6 requirements](https://eecs4982.eecs.umich.edu/mde/EGMStoryMap#the-critic-review-and-implementation-readiness). The proposed stack and features are described in [[Project Architecture and Features]].

## AGENTS.md content

### Execution and scope

- Read the relevant wiki design, current source files, and nearby tests before changing code. Identify the task's assumptions, invariants, dependencies, and edge cases; state unresolved decisions instead of inventing them.
- Write concise, idiomatic code with direct data flow. Avoid enterprise abstractions, dependency injection, DTO or ORM wrappers, and abstractions used only once. Keep changes within the requested feature and its direct dependencies.
- Review the proposed approach and the finished diff for correctness, unnecessary complexity, and consistency with existing code. Report any adjacent issue that affects the task without silently expanding the edit.
- Give short, actionable explanations of changes and verification. Follow established project conventions, and use names that describe purpose. Comments should explain *why* a non-obvious choice exists.

### Toolchain and architecture

- Build the iPhone client with the current stable Swift, SwiftUI, Xcode, and Apple SDKs available to the team. Use modern Swift language features, native structured concurrency, and SwiftUI state management. Avoid legacy threading, publisher wrappers, and mixed-language patterns when native APIs suffice.
- The current back-end proposal is Python 3.12 or newer with Starlette, Granian, and SQLite3. Use current stable, compatible library versions and idiomatic Python. Confirm the stack with the team before treating the proposal as final.
- Keep the OpenAI API key on the server. Use the Audio Transcriptions API for requested transcription and the Responses API for requested reflection, according to the permissions and data boundaries in [[Project Architecture and Features]].
- Prefer a simple, tutorial-level proof of concept. Do not add enterprise-scale concurrency, distributed infrastructure, container requirements, complex authorization flows, or offline synchronization without a project requirement. A saved local draft and recoverable upload remain part of the approved design.

### State, data, and review

- Preserve a user's original dream text or recording before any network or AI operation. A failed request must leave that source available for retry.
- Use explicit record and revision IDs when processing transcripts or AI results; do not attach a result to a deleted or superseded dream. Use SQLite transactions and atomic upserts when updating existing records.
- Keep generated summaries, tags, and reflection text distinct from user-authored text. Send only the selected record and context the user has allowed to the model.
- Before handing off implementation, inspect every changed file, run the relevant checks, and explain any checks that could not run. Keep code and design understandable to every team member responsible for the module.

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
