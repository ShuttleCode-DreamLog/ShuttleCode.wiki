# DreamLog: Project Architecture and Features

Current design baseline: repository `main` at [`4ffed0c`](https://github.com/ShuttleCode-DreamLog/ShuttleCode/commit/4ffed0c), inspected 8 December 2026; SQLite schema v12. This page describes the implemented system and the remaining product scope. [[View UI/UX|View-UI-UX]] supplies the screen contracts and usability rationale. Use this page and the actual API for current decisions.

## 1. The Elevator Pitch

Dream details fade quickly, and a growing journal can be difficult to organize or understand. DreamLog captures typed accounts, organizes them into summaries and tags, and supports personal reflection using permitted dream history and life notes. Recurring patterns link back to recorded evidence. Interpretations are tentative, and users control AI eligibility and deletion. On-device voice input helps capture the account, while generated scene images remain clearly labeled creative interpretations.

## 2. The Technical Plan

### Scope and delivery stages

The StoryMap baseline contains 19 Skeletal and nine MVP cards, recorded in the original Exhibit E-DA. Feature labels describe the planned delivery stage, not whether a capability happens to have been implemented early. The original Arc A/C/D grouping is not the current build sequence. [[Code Review]] links the 19 Skeletal feature cards and nine MVP feature cards to their owners and implementation paths. Pattern discovery belongs to the Skeletal StoryMap layer; natural-language search and follow-up discussion are MVP capabilities already present in the implementation.

| Area | Current behavior | Scope boundary |
| --- | --- | --- |
| Capture and journal | Text CRUD, on-device dictation into editable text, local drafts, queued resend, custom tags, filters and semantic search | Saved audio and server transcription are not used |
| Reflection | AI title/summary/library tags, tag corrections, analysis with selected life notes and related earlier dreams, SSE discussion and editor handoff | Visible multi-role discussion controls |
| Life context | Dated and ongoing notes, explicit save, photos, semantic search, per-note eligibility; separate Profile fields | Weekly check-in and reminders |
| Patterns | Indexing, recurring groups, evidence, Garden, manual creation, membership edits, rename, split and group deletion | No separate dismissed-pattern archive |
| Visuals | Scene image generation, retained results, authenticated viewing, deletion and dream preview selection | Image editing and video |
| Privacy | Version-and-text notice gate, device identity, owner-scoped APIs, item permissions, history setting and whole-journal deletion | Course-end cleanup remains an operational commitment |

### System overview

```mermaid
flowchart LR
    UI[SwiftUI screens and observable models] --> API[APIClient: HTTPS JSON and SSE]
    UI --> Drafts[Local SQLite dream drafts]
    Mic[Microphone] --> Speech[Apple SpeechAnalyzer on device]
    Speech --> UI
    API --> Server[Starlette on Granian HTTPS]
    Server --> DB[SQLite: records, sources, tasks, vectors]
    DB --> Worker[In-process task worker]
    Worker --> Vertex[Vertex AI: text, embeddings and images]
    Worker -. task-change SSE .-> API
    Server --> Vertex
```

The deployment target is a Google Cloud Ubuntu VM under systemd; this source review does not establish the currently running remote commit. Starlette and Granian serve the same API used locally. Direct SQL uses aiosqlite, with SQLite and the sqlite-vector extension; photos are stored as authenticated database BLOBs. Native iOS uses SwiftUI, Observation, structured concurrency, URLSession, SQLite and device-only Keychain. There is no account-login screen, ORM or separate job server.

Only the backend calls Vertex AI. `providers.py` uses its OpenAI-compatible text endpoint, embedding prediction endpoint and native image-generation endpoint with short-lived OAuth credentials. The deployed VM obtains tokens through its service account; local development uses the configured gcloud token command. This replaces the earlier Gemini API-key deployment plan. Actual model identifiers are environment configuration, not client constants.

Debug uses `https://127.0.0.1:8443`; Release uses `https://34.66.84.214`. Everyday development uses the local backend. A release check may explicitly override the endpoint and trust the deployed certificate. See [[Getting Started]].

### Component 1: Dream capture and organization

The editor stores typed changes in local SQLite drafts. Save dream, Back, editor departure and backgrounding attempt a server commit. A stable UUID and `base_revision` protect identity and detect stale edits. Failed or uncertain saves preserve input; uncertain requests reconcile before retrying. Cancel’s Discard restores the starting edit. Journal reload resends eligible queued drafts, excluding conflicts and drafts actively being edited.

Saving a new text revision schedules eligible `organize` work without waiting for AI. Organization produces a title, summary and at most five matching tags from the owner’s existing library; unknown labels are discarded, and an empty library yields no automatic tags. User-specified titles are preserved. Starter tag suggestions require explicit Save before creation and Done to attach. Regenerate suggestions makes an explicit provider request using requirements and library labels, without dream text. Metadata-only edits do not trigger the text pipeline. Search combines filters with semantic ranking and a text fallback when semantic search is unavailable.

Implementation: [ios/DreamLog/DreamModel.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/ios/DreamLog/DreamModel.swift), [ios/DreamLog/LocalStore.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/ios/DreamLog/LocalStore.swift), [ios/DreamLog/Dictation.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/ios/DreamLog/Dictation.swift), [backend/dreams.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/backend/dreams.py), [backend/tag_library.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/backend/tag_library.py).

Dictation streams microphone buffers into Apple’s on-device `SpeechAnalyzer`; recognized text enters the same draft and save pipeline as typing. Confirm finishes recognition; Cancel restores the pre-dictation text. Audio is neither saved nor sent to the backend. Microphone permission and language-model availability are handled on the phone. An untouched empty composer makes no journal write.

### Component 2: Analysis and discussion

Analysis uses the current dream and eligible context, tracks source revisions, and exposes sources to the user. The global `use_history` setting controls whether life notes and earlier dreams are included as context; item permissions further restrict use. The backend selects recent eligible life notes; the source sheet also lets the user add, remove or undo a note choice for the next Update Analysis. When history is enabled, vector search shortlists eligible earlier dreams and model selection chooses up to three for cited comparison. Selection and output persistence recheck ownership, permissions and revisions. Saving a text revision and explicit Update Analysis follow the current scheduling rules; stale output is distinguishable from current output.

Discussion replies stream over SSE, with persisted conversation/message/source state. Start afresh keeps older messages visible but excludes them from later turns. Updating analysis starts discussion afresh. User-message actions open the dream editor or a new Life note editor and require completing the save. The label Remember in profile does not imply a write to Settings Profile. The current implementation is not the original visible multi-agent panel.

Implementation: [backend/analysis.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/backend/analysis.py), [backend/discussion.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/backend/discussion.py), [backend/streams.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/backend/streams.py), [ios/DreamLog/AIModels.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/ios/DreamLog/AIModels.swift).

### Component 3: Life context and Profile

Life notes support title, text, date, ongoing status, AI permission, and up to five JPEG/PNG photos, including photo-only notes. Existing notes open for reading; Edit enables changes. Save is explicit; closing modified input offers Save and close, Discard or Keep editing. Unsubmitted note input/photos remain in editor memory, unlike persistent dream drafts.

Only eligible note text contributes to analysis; photos are not current text-analysis sources. Note changes and permission changes participate in dependency invalidation. Notes search supports semantic ranking with text fallback. Profile is a separate extensible string dictionary through `/v1/me/profile`; its fields do not automatically enter AI context.

Implementation: [backend/memories.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/backend/memories.py), [backend/photos.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/backend/photos.py), [backend/profiles.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/backend/profiles.py), [ios/DreamLog/NoteModels.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/ios/DreamLog/NoteModels.swift).

### Component 4: Patterns and history search

Revision-aware indexing, occurrence matching and finding refresh maintain persistent pattern groups and their evidence. The Garden and findings list use backend results, rather than a second local pattern model. Counts refer to supporting recorded dreams, not how often the user dreams. Automatic recurring groups require at least three supporting dreams; related groups and manual creation use a two-dream minimum.

Rename changes the label and can restore the generated name. The Pattern tab’s + creates a named group from selected dreams. Supporting dreams can be added or removed; Dismiss on the pattern page deletes the whole group while retaining its dreams. Split moves selected dreams and preserves separation constraints. These changes do not rewrite dream text. The app handles insufficient history, unavailable vectors and task failures. Vector search is part of the current system, rather than a future dependency.

Implementation: [backend/patterns.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/backend/patterns.py), [ios/DreamLog/PatternsView.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/ios/DreamLog/PatternsView.swift).

### Component 5: Visual reconstruction

A saved dream’s Visuals section starts with editable scene text taken from that dream, without an extra AI call. Generate submits a stable request UUID and source revision. The server stores the request, schedules `generate_image`, checks permission before sending and saving, and retains the resulting image as a separate database BLOB. Each result records its prompt, model and source revision; an older revision is labeled. The user can select a ready image as the journal preview or delete it. Images are creative output, not new evidence for analysis or patterns.

Same-ID retries do not create a second request. An interrupted provider dispatch is recorded as uncertain instead of automatically incurring another image charge; generating again requires explicit confirmation. Dream or journal deletion and permission revocation prevent late results from restoring content. Image editing, video and a separate unsaved-image “Keep” step are not implemented.

Implementation: [backend/visuals.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/backend/visuals.py), [ios/DreamLog/Visuals.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/ios/DreamLog/Visuals.swift).

### Component 6: Identity, permissions and deletion

The phone creates or loads a random lowercase UUID stored only in device-only, nonsynchronized Keychain. Every API request uses `Authorization: Bearer <user_id>`. The UI never displays that credential. A Keychain failure stops startup and offers retry rather than a temporary identity. The backend resolves the bearer user and scopes record access by ownership; request-body IDs do not establish authorization.

First launch requires privacy acknowledgment before the main interface or ordinary API traffic. The shared six-part notice and Settings privacy text cover AI inputs, deletion versus provider retention, server access, permission switches, recording handling, and whole-journal/course-end handling. Acknowledgment includes both notice version and content fingerprint. Changed text or version reopens the notice; prior acknowledgment enables the deletion exit. Notice version 6 explains that voice input is transcribed on the phone, with no retained or uploaded audio. Course-end server cleanup remains an operational commitment.

After acknowledgment, launch loads `GET /v1/me` and aligns phone timezone/reminder fields with at most one launch-time PUT, preserving returned history preferences. User changes send timezone, reminder weekday and history together and apply the server response. The current schema defaults `use_history` to true; this differs from E-DA's earlier separate context switches defaulting off.

Delete my journal confirms the action, cancels in-flight requests, persists deletion state and sends `DELETE /v1/me`. Server success is followed by local store/cache/defaults/notification/identity cleanup and a fresh first-launch state. Failed deletion remains retryable. Erase this phone only is a separately confirmed recovery option and does not establish that the server journal was deleted.

Implementation: [ios/DreamLog/AppModel.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/ios/DreamLog/AppModel.swift), [ios/DreamLog/Identity.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/ios/DreamLog/Identity.swift), [ios/DreamLog/PrivacyNotice.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/ios/DreamLog/PrivacyNotice.swift), [backend/web.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/backend/web.py), [backend/records.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/backend/records.py).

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
| Separate factual records and creative media | Prevent generated visual details from silently becoming dream evidence. |

Keeping source writes separate from inference lets capture complete even when a provider is slow or unavailable. Revision checks are necessary because canceling a client request cannot guarantee that remote generation stopped. Persisted task state and permission checks at result attachment protect the saved record without requiring a separate job service.

The native interface uses the same backend contracts for local and Ubuntu deployment. SQLite keeps owner, source and derived-state changes in explicit transactions, while the on-device draft store protects interrupted writing. Speech is the exception to server-side inference: Apple’s on-device recognizer converts microphone input into ordinary editable text, so this capture path needs no server audio storage or transcription job.

The usability rationale for navigation, section folding, source visibility and editor actions is in [[View UI/UX|View-UI-UX]].

## 4. Detailed implementation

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
| Runtime | `main.py`, `dreamlogd.py`, `db.py`, `config.py`, `tasks.py`, `providers.py`, `schema.sql` | Database schema v12, task and usage records |

Voice capture uses `Dictation.swift` and Apple Speech/AVFoundation. Visual generation and preview selection use `Visuals.swift`, `visuals.py`, `dream_visuals` and `dreams.favorite_visual_id`. Manual context choices use `analysis_note_choices`; semantic note search uses `memory_vectors`.

Swift files are under `ios/DreamLog/`; Python files under `backend/`. `db.py` handles supported additive upgrades to schema v12. A schema mismatch must not silently reset user data. The repository [API reference](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/docs/API.md) describes request/response fields; [route registration](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/backend/main.py) defines the live route surface.

### 4.2 API surface

| Feature | Routes |
| --- | --- |
| User settings and journal deletion | `GET/PUT/DELETE /v1/me` |
| Profile | `GET/PUT /v1/me/profile` |
| Journal | `GET /v1/dreams`; `GET/PUT/DELETE /v1/dreams/{id}`; `POST /v1/dreams/search`; `GET /v1/tags` |
| AI eligibility and corrections | `PUT /v1/dreams/{id}/permissions`; `PUT /v1/dreams/{id}/corrections` |
| Analysis | `GET /v1/dreams/{id}/analysis`; `POST .../analysis/refresh`; `PUT/DELETE .../analysis/notes/{memory_id}` |
| Discussion | `GET /v1/dreams/{id}/conversation`; `POST .../conversation/messages`; `POST .../conversation/restart` |
| Notes and photos | `/v1/memories`, `/v1/memories/{id}`, `/v1/memories/search`, `/v1/memories/{id}/photos/{photo_id}` |
| Custom tags | `/v1/tag-library`, `/v1/tag-library/{id}`, `PUT /v1/dreams/{id}/tags`; `POST /v1/tag-library/suggestions` |
| Patterns | `GET /v1/patterns`; `POST /v1/patterns/groups`; group `/label`, `/dismiss`, `/split`, `/dreams` and DELETE routes |
| Visuals | `GET/POST /v1/dreams/{id}/visuals`; `GET/DELETE .../visuals/{visual_id}`; `PUT .../visuals/favorite` |
| Task updates and retry | `GET /v1/tasks/changes` (SSE); `POST /v1/tasks/{id}/retry` |

Requests use authenticated HTTPS JSON; discussion responses use SSE. IDs remain stable, revisions detect stale writes, and another owner's record is inaccessible. Record reads include relevant task states. While work is pending, screens use the authenticated task-change SSE stream to reload; foreground and manual refresh also reload without a polling timer.

### 4.3 Verification and deployment

[[Getting Started]] gives the local launch and test commands. Backend tests cover ownership, settings/deletion, journal revisions, notes/photos/profile, permissions, processing, analysis, discussion, patterns, tags and concurrency. Swift unit tests and UI suites cover model and screen behavior; the HTTPS scheme explicitly tests the configured backend. Tests should use local invented data. A documentation update or seeded screenshot is not a fresh test pass or a live AI validation.

The [deployment guide](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/docs/ProductionTransition.md) records systemd, TLS, server data and environment configuration. The [coding instructions](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/CLAUDE.md) define current development constraints. [[Code Review]] assigns modules for review. Preserve these boundaries when extending the system: save source data before inference, retain failed edits, enforce ownership and eligibility on reads/writes, reject obsolete asynchronous results, and distinguish planned features from current routes.

### 4.4 Runtime and storage lifecycle

At startup, [main.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/backend/main.py) opens the database, applies supported migrations and starts the in-process task worker. [schema.sql](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/backend/schema.sql) defines owner-linked records and cascading relationships, while [db.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/backend/db.py) preserves existing data through schema v12. [tasks.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/backend/tasks.py) persists work state and rejects obsolete results; [providers.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/backend/providers.py) owns OAuth, text, embedding and image requests. [config.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/backend/config.py) bounds input sizes and per-user/global usage. These shared blocks keep provider latency outside the source-record save transaction.

The phone retains unsent dream drafts in its own SQLite file and keeps identity only in Keychain. The server owns saved dreams, notes, profiles, tag selections, source links, conversations, vectors, groups, visual BLOBs and task/usage state. A content revision change invalidates dependent work instead of overwriting a newer source. Whole-journal deletion removes owner-scoped server state before normal local identity reset.
