# DreamLog: Project Architecture and Features

Current design baseline: repository `main` at `99f5e65`, 11 November 2026; SQLite schema v8. This page describes the implemented system and the remaining product scope. [[View UI/UX|View-UI-UX]] supplies the screen contracts and usability rationale. [[Architecture Design History|Architecture-Design-History]] preserves the earlier complete plan, including numbered sections referenced by existing code comments; use this page and the actual API for current decisions.

## 1. The Elevator Pitch

Dream details fade quickly, and a growing journal can be difficult to organize or understand. DreamLog captures typed accounts, organizes them into summaries and tags, and supports personal reflection using permitted dream history and life notes. Recurring patterns link back to recorded evidence. Interpretations are tentative, and users control AI eligibility and deletion. Voice capture and creative visual reconstruction remain planned extensions.

## 2. The Technical Plan

### Scope and delivery stages

The StoryMap baseline contains 19 Skeletal and nine MVP cards, recorded in [[Exhibit E-DA|Exhibit-E-DA]]. Feature labels describe the planned delivery stage, not whether a capability happens to have been implemented early. The original Arc A/C/D grouping is retained in the historical plan; it is not the current build sequence. Pattern discovery belongs to the Skeletal StoryMap layer; natural-language search and follow-up discussion are MVP capabilities already present in the implementation.

| Area | Current behavior | Planned extension |
| --- | --- | --- |
| Capture and journal | Text CRUD, local drafts, automatic commit attempts, queued resend, custom tags, date/mood/tag filters and semantic search | Voice capture and editable transcript review |
| Reflection | AI title/summary/tags, corrections, analysis with sources, request-driven SSE discussion, user-message handoff to editors | Visible tone/perspective panel, manual choice of context inputs |
| Life context | Dated and ongoing notes, explicit save, photos, semantic search, per-note eligibility; separate Profile fields | Weekly check-in and reminders |
| Patterns | Indexing, recurring groups, evidence, counts/trends, Garden, rename, per-dream dismissal and split | No manual pattern-creation flow is currently offered |
| Visuals | No complete generation or version-management app flow | Scene images, kept versions and preview choice; later video |
| Privacy | Version-and-text notice gate, device identity, owner-scoped APIs, item permissions, history setting and whole-journal deletion | Course-end cleanup remains an operational commitment |

### System overview

```mermaid
flowchart LR
    UI[SwiftUI screens and observable models] --> API[APIClient: HTTPS JSON and SSE]
    UI --> Drafts[Local SQLite dream drafts]
    API --> Server[Starlette on Granian HTTPS]
    Server --> DB[SQLite: records, sources, tasks, vectors]
    DB --> Worker[In-process task worker]
    Worker --> Vertex[Vertex AI: text and embeddings]
    Server --> Vertex
```

The backend runs on a Google Cloud Ubuntu VM under systemd. Starlette and Granian serve the same API used locally. Direct SQL uses aiosqlite, with SQLite and the sqlite-vector extension; photos are stored as authenticated database BLOBs. Native iOS uses SwiftUI, Observation, structured concurrency, URLSession, SQLite and device-only Keychain. There is no account-login screen, ORM or separate job server.

Only the backend calls Vertex AI. `providers.py` uses its OpenAI-compatible text endpoint and embedding prediction endpoint with short-lived OAuth credentials. The deployed VM obtains tokens through its service account; local development uses the configured gcloud token command. This replaces the earlier Gemini API-key deployment plan. Actual model identifiers are environment configuration, not client constants.

Debug uses `https://127.0.0.1:8443`; Release uses `https://34.66.84.214`. Everyday development uses the local backend. A release check may explicitly override the endpoint and trust the deployed certificate. See [[Getting Started]].

### Component 1: Dream capture and organization

The editor stores typed changes in local SQLite drafts. Done, Back, editor departure and backgrounding attempt a server commit. A stable UUID and `base_revision` protect identity and detect stale edits. Failed or uncertain saves preserve input; uncertain requests reconcile before retrying. Revert restores the starting edit. Journal reload resends eligible queued drafts, excluding conflicts and drafts actively being edited.

Saving a new text revision schedules eligible `organize` work without waiting for AI. Organization produces a title, summary and descriptive AI tags; user-specified titles are preserved. Custom tags use a separate shared user library and selection endpoints. Metadata-only edits do not trigger the text pipeline. Search combines filters with semantic ranking and a text fallback when semantic search is unavailable.

### Component 2: Analysis and discussion

Analysis uses the current dream and eligible context, tracks source revisions, and exposes sources to the user. The global `use_history` setting controls whether life notes and earlier dreams are included as context; item permissions further restrict use. Sources are chosen by the backend, not by the proposed manual source picker. Saving a text revision and explicit Update Analysis follow the current scheduling rules; stale output is distinguishable from current output.

Discussion replies stream over SSE, with persisted conversation/message/source state. Start afresh keeps older messages visible but excludes them from later turns. Updating analysis starts discussion afresh. User-message actions open the dream editor or a new Life note editor and require completing the save. The label Remember in profile does not imply a write to Settings Profile. The current implementation is not the original visible multi-agent panel.

### Component 3: Life context and Profile

Life notes support title, text, date, ongoing status, AI permission, and up to five JPEG/PNG photos, including photo-only notes. Existing notes open for reading; Edit enables changes. Save is explicit; closing modified input offers Save and close, Discard or Keep editing. Unsubmitted note input/photos remain in editor memory, unlike persistent dream drafts.

Only eligible note text contributes to analysis; photos are not current text-analysis sources. Note changes and permission changes participate in dependency invalidation. Notes search supports semantic ranking with text fallback. Profile is a separate extensible string dictionary through `/v1/me/profile`; its fields do not automatically enter AI context.

### Component 4: Patterns and history search

Revision-aware indexing, occurrence matching and finding refresh maintain persistent pattern groups and their evidence. The Garden and findings list use backend results, rather than a second local pattern model. Counts refer to supporting recorded dreams, not how often the user dreams. Recurring groups require multiple supporting dreams.

Rename changes the label and can restore the generated name. Dismiss excludes a particular supporting dream from the group; it is not the original Hide Pattern / Dismissed / Restore design. Split moves selected dreams and preserves separation constraints. These changes do not rewrite dream text. The app handles insufficient history, unavailable vectors and task failures. Vector search is part of the current system, rather than a future dependency.

### Component 5: Visual reconstruction

The product plan retains scene → generate → review → keep version → choose preview / delete version. This is creative output, separate from factual dream evidence. The current app does not implement the complete voice, image, video or image-version workflows. Their original designs are preserved in the exhibits and historical architecture; sample prototype outcomes are not backend completion evidence.

### Component 6: Identity, permissions and deletion

The phone creates or loads a random lowercase UUID stored only in device-only, nonsynchronized Keychain. Every API request uses `Authorization: Bearer <user_id>`. The UI never displays that credential. A Keychain failure stops startup and offers retry rather than a temporary identity. The backend resolves the bearer user and scopes record access by ownership; request-body IDs do not establish authorization.

First launch requires privacy acknowledgment before the main interface or ordinary API traffic. The shared six-part notice and Settings privacy text cover AI inputs, deletion versus provider retention, server access, permission switches, recording handling, and whole-journal/course-end handling. Acknowledgment includes both notice version and content fingerprint. Changed text or version reopens the notice; prior acknowledgment enables the deletion exit. Recording and project-end cleanup are described as planned where applicable.

After acknowledgment, launch loads `GET /v1/me` and aligns phone timezone/reminder fields with at most one launch-time PUT, preserving returned history preferences. User changes send timezone, reminder weekday and history together and apply the server response. The current schema defaults `use_history` to true; this differs from E-DA's earlier separate context switches defaulting off.

Delete my journal confirms the action, cancels in-flight requests, persists deletion state and sends `DELETE /v1/me`. Server success is followed by local store/cache/defaults/notification/identity cleanup and a fresh first-launch state. Failed deletion remains retryable. Erase this phone only is a separately confirmed recovery option and does not establish that the server journal was deleted.

## 3. Alternatives and design decisions

| Choice | Structural reason |
| --- | --- |
| Native SwiftUI and observable models | Match iOS interaction patterns and keep screen state close to its behavior. HTML remains a study artifact. |
| One Ubuntu application process, SQLite and direct SQL | Fit the course deployment and keep ownership, revisions and task writes in explicit transactions. |
| Server-side Vertex AI | Centralize credentials, provider configuration and permission-aware context selection. |
| Persistent revision-keyed work | Keep capture responsive and prevent obsolete AI results from attaching to newer or deleted records. |
| Local dream drafts, explicit note saves | Preserve interrupted capture while retaining deliberate review of life-context edits and photos. |
| Derived patterns with editable evidence | Let users inspect and correct grouping without changing original accounts. |
| Shared privacy text and separate item permissions | Keep disclosure consistent while allowing per-record processing decisions. |
| Separate factual records and future creative media | Prevent generated visual details from silently becoming dream evidence. |

The usability rationale for navigation, section folding, source visibility and editor actions is in [[View UI/UX|View-UI-UX]]. Historical rejected alternatives and detailed planned algorithms remain in [[Architecture Design History|Architecture-Design-History]].

## 4. Current implementation reference

### 4.1 Code and storage map

| Area | Main files | Persistent state |
| --- | --- | --- |
| Shell/Home | `RootView.swift`, `Shell.swift`, `Theme.swift`, `Home.swift`, `Bubbles.swift` | Device navigation preferences |
| Identity/settings | `AppModel.swift`, `APIClient.swift`, `Identity.swift`, `PrivacyNotice.swift`, `Settings.swift`; `records.py`, `web.py` | Keychain, preferences, `users` |
| Journal | `DreamEditor.swift`, `DreamModel.swift`, `JournalModel.swift`, `JournalView.swift`, `LocalStore.swift`; `dreams.py` | Phone drafts; `dreams`, organization outputs and AI tags |
| Tags | `TagLibrary.swift`; `tag_library.py` | User tag library and dream selections |
| Analysis/discussion | `DreamDetail.swift`, `AIModels.swift`, `Discussion.swift`; `analysis.py`, `discussion.py`, `streams.py` | Outputs, sources, conversations, messages |
| Life notes/Profile | `NotesView.swift`, `NoteModels.swift`, `ProfileSettings.swift`; `memories.py`, `photos.py`, `profiles.py` | Memories, photos, profile JSON |
| Patterns | `PatternsView.swift`; `patterns.py` | Dream vectors, occurrences, groups, memberships, corrections, separations |
| Runtime | `main.py`, `dreamlogd.py`, `db.py`, `config.py`, `tasks.py`, `providers.py`, `schema.sql` | Database schema v8, task and usage records |

Swift files are under `ios/DreamLog/`; Python files under `backend/`. `db.py` handles supported additive upgrades to schema v8. A schema mismatch must not silently reset user data. The repository [API reference](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/docs/API.md) describes request/response fields; [route registration](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/backend/main.py) defines the live route surface.

### 4.2 API surface

| Feature | Routes |
| --- | --- |
| User settings and journal deletion | `GET/PUT/DELETE /v1/me` |
| Profile | `GET/PUT /v1/me/profile` |
| Journal | `GET /v1/dreams`; `GET/PUT/DELETE /v1/dreams/{id}`; `POST /v1/dreams/search`; `GET /v1/tags` |
| AI eligibility and corrections | `PUT /v1/dreams/{id}/permissions`; `PUT /v1/dreams/{id}/corrections` |
| Analysis | `GET /v1/dreams/{id}/analysis`; `POST .../analysis/refresh` |
| Discussion | `GET /v1/dreams/{id}/conversation`; `POST .../conversation/messages`; `POST .../conversation/restart` |
| Notes and photos | `/v1/memories`, `/v1/memories/{id}`, `/v1/memories/search`, `/v1/memories/{id}/photos/{photo_id}` |
| Custom tags | `/v1/tag-library`, `/v1/tag-library/{id}`, `PUT /v1/dreams/{id}/tags` |
| Patterns | `GET /v1/patterns`; group `/label`, `/dismiss`, `/split` routes |
| Task retry | `POST /v1/tasks/{id}/retry` |

Requests use authenticated HTTPS JSON; discussion responses use SSE. IDs remain stable, revisions detect stale writes, and another owner's record is inaccessible. Record reads include relevant task states; the app does not run a task polling timer.

### 4.3 Verification and deployment

[[Getting Started]] gives the local launch and test commands. Backend tests cover ownership, settings/deletion, journal revisions, notes/photos/profile, permissions, processing, analysis, discussion, patterns, tags and concurrency. Swift unit tests and UI suites cover model and screen behavior; the HTTPS scheme explicitly tests the configured backend. Tests should use local invented data. A documentation update or seeded screenshot is not a fresh test pass or a live AI validation.

The [deployment guide](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/docs/ProductionTransition.md) records systemd, TLS, server data and environment configuration. The [coding instructions](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/CLAUDE.md) define current development constraints. [[Code Review]] assigns modules for review. Preserve these boundaries when extending the system: save source data before inference, retain failed edits, enforce ownership and eligibility on reads/writes, reject obsolete asynchronous results, and distinguish planned features from current routes.
