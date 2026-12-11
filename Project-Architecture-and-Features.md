# Project Architecture and Features

## 1. Elevator pitch

DreamLog helps users capture dreams before details fade, revisit them and explore connections with life events. Typed or dictated accounts become a searchable journal with summaries, source-linked reflection and recurring patterns. Scene images provide creative interpretations. Users control AI access and can delete individual records or the whole journal.

## 2. Engine architecture

![DreamLog engine: phone, HTTPS backend, SQLite and Vertex AI](https://raw.githubusercontent.com/wiki/ShuttleCode-DreamLog/ShuttleCode/images/final-doc/engine.png)

The native SwiftUI app sends authenticated HTTPS requests to Starlette on Granian. SQLite stores source records and derived results; an in-process worker performs background AI tasks. Only the backend calls Vertex AI. Speech recognition runs on the phone and produces ordinary editable text.

This page describes source [`42da6a2`](https://github.com/ShuttleCode-DreamLog/ShuttleCode/commit/42da6a2), with schema v16. [[Code Review]] and [[Team Roster]] map all 19 Skeletal and nine MVP cards to their owners. [[Getting Started]] covers local setup.

The sections below follow the diagram block by block: what the block does, how it is implemented, and which features it carries.

### On-device speech

Apple’s `SpeechAnalyzer` turns microphone input into text on the phone. Home’s Hold To Record control and the editor’s record dock share this pipeline: holding records, releasing keeps the recognized words, and sliding up cancels. The words arrive in the ordinary dream editor as editable text, so a dictated dream is saved, revised and analyzed exactly like a typed one. Audio is never saved or uploaded, which is why the backend has no recording lifecycle to manage.

Code: [Dictation.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/Dictation.swift), [Home.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/Home.swift), [DreamEditor.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/DreamEditor.swift).

### SwiftUI + observable models

The screens and their observable models hold the state of the journal, life notes, patterns and visuals, and decide what the user may do next. The first-launch notice gates ordinary API calls; version or text changes require renewed acknowledgment, and Settings reads the same six privacy sections. After the notice, the sign-in screen registers or signs in with email and password. Launch fetches user settings and may align phone timezone/reminder fields once while preserving the server’s history choice.

For capture, the editor commits through a stable UUID and `base_revision`; failed saves retain input, and uncertain saves reconcile before retrying. Journal browsing combines date, mood and tag filters with semantic search and text fallback. Users can create, rename, delete and attach tags, and suggested tags require explicit saving. On a dream’s page, users can add or remove life notes for the next analysis and inspect the evidence an analysis used, so outdated output is recognizable. In discussion, the composer can attach a life note; a New fact card offers an AI-written sentence for Life notes, and a New detail card offers the user’s words for the dream or a life note. Both open editors for explicit saving; neither changes Settings Profile fields.

The Garden and the pattern list display the same backend results. Users can create a group, rename it, add or remove supporting dreams, split selected dreams into a separate group, or dismiss it. For scene images, the model holds an editable scene, and saved images can be reopened, deleted or selected as the dream preview without another generation request. Sign out clears this phone’s data while preserving the server account; whole-journal deletion cancels requests, deletes the account and server journal, then clears the phone, and both return to the privacy and sign-in flow. A failed deletion remains retryable.

Code: [AppModel.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/AppModel.swift), [PrivacyNotice.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/PrivacyNotice.swift), [SignIn.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/SignIn.swift), [DreamModel.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/DreamModel.swift), [JournalModel.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/JournalModel.swift), [DreamDetail.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/DreamDetail.swift), [Discussion.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/Discussion.swift), [TagLibrary.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/TagLibrary.swift), [NoteModels.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/NoteModels.swift), [PatternsView.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/PatternsView.swift), [Visuals.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/Visuals.swift), [Settings.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/Settings.swift).

### APIClient

Every request from the app goes through one client. It speaks HTTPS to the configured server and attaches the account UUID as a Bearer credential, so no screen builds its own request or handles identity. Ordinary calls return JSON. Two kinds of reply arrive as server-sent events: a discussion answer streams in as it is written, and task-change events tell a waiting screen that a summary, analysis, pattern or image is ready, which refreshes it without a polling timer. Because a save names its record by UUID and revision, and an image request carries its own request UUID, repeating a request after a lost reply does not create a second record or a second generation.

Code: [APIClient.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/APIClient.swift).

### Local storage

The phone keeps two things of its own. Meaningful dream text lives in local SQLite drafts while it is being written, so an interrupted save loses nothing; queued drafts resend on reload, and an untouched empty composer creates no journal entry. Unsaved life-note input stays in its open editor instead of this queue. The account UUID lives in device-only, nonsynchronized Keychain. Keychain failure stops startup instead of creating a fallback identity. Sign out and whole-journal deletion clear local storage, preferences and identity; erasing only the phone does not claim server deletion.

Code: [LocalStore.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/LocalStore.swift), [Identity.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/Identity.swift).

### Starlette / Granian

Starlette on Granian serves every route over HTTPS. Each request is resolved to a user from its Bearer UUID, and record ownership is checked; a body-supplied owner is never sufficient. Registration or sign-in returns the account UUID, and passwords are stored as salted scrypt hashes.

The request handlers store source records first and answer before any AI work runs. Saving a dream checks its revision, stores the text and then schedules organization. Life notes store text, dates, ongoing status, AI permission and up to five JPEG/PNG photos, and Profile uses a separate string dictionary that does not automatically enter AI context. The tag library supports creating, renaming, deleting and attaching tags; regenerating suggestions sends requirements and library labels, not dream text. Pattern corrections (create, rename, membership, split and dismiss) are applied here, and a dismissal is recorded so the group is not offered again while its dreams remain. A visual request with a stable request UUID and source revision is queued; same-ID retries are idempotent. Deleting a single dream, which the app confirms in a dialog first, removes in one transaction the dream with its summary, tags, analysis, images and discussion, the analyses of other dreams and the discussion replies that were written with it, and its pattern memberships, then schedules a refresh of the pattern findings. Whole-journal deletion removes the account and every row the user owns.

Two features call Vertex AI directly from a request instead of the worker, because the user is waiting. Search embeds the query and ranks dreams or notes by meaning, with a text fallback. Discussion streams replies over SSE and stores the conversation; Start afresh deletes the conversation messages, and updating analysis starts discussion afresh.

Code: [main.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/main.py), [web.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/web.py), [accounts.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/accounts.py), [dreams.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/dreams.py), [memories.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/memories.py), [photos.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/photos.py), [profiles.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/profiles.py), [tag_library.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/tag_library.py), [discussion.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/discussion.py), [streams.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/streams.py), [records.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/records.py).

### Persistent task worker

An in-process worker performs the AI work that can finish after the user has moved on. Each task’s status is stored in SQLite, so queued work survives a restart. Before attaching a result, the worker rechecks source revision and permission; deleted or obsolete inputs cannot regain a current output. Finished tasks emit the task events that refresh the app, and failed AI work leaves the saved account readable.

Organization runs after each new text revision: AI supplies a title, summary and up to five matching labels from the user’s existing tag library; it preserves user-written titles and cannot invent library entries. Creating a library tag queues a retag pass over organized dreams; it adds suitable matches without changing titles, summaries or analyses, and respects removed tags. A life note without a title gets one written from its text.

Analysis uses the current dream and eligible context. The history switch controls use of life notes and earlier dreams, with item permissions providing additional restrictions. Recent notes are selected automatically, vector retrieval shortlists earlier dreams, and model selection chooses up to three for cited comparison. Source identities and revisions are retained with the result.

For patterns, revision-aware indexing creates vectors and occurrences; matching and finding refresh maintain groups with supporting dream evidence. Automatic recurring groups require three supporting dreams; related and manually created groups use a two-dream minimum. Counts describe recorded evidence, not the user’s actual dream frequency, and the user’s corrections constrain later grouping.

Image generation retains each result with its prompt, model and source revision. An uncertain provider dispatch requires explicit retry instead of automatically making another potentially billable request, and permission changes and deletion prevent late results from restoring content.

Code: [tasks.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/tasks.py), [analysis.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/analysis.py), [patterns.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/patterns.py), [visuals.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/visuals.py), [dreams.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/dreams.py), [memories.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/memories.py).

### SQLite

One SQLite database holds everything the server knows. It keeps source records (dreams with their revisions, life notes, photos and Profile fields), derived results (summaries, tags, analyses with their sources, conversations, pattern groups and occurrences, vectors and generated images) and the task queue, each row owned by one user. The handlers and the worker use direct SQL transactions, which keeps ownership and revision checks explicit. Source records, AI interpretations and creative images are stored separately, so generated images remain separate from factual dream evidence and a changed note or dream can invalidate the output that depended on it. Additive migrations preserve earlier journals through schema v16.

Code: [schema.sql](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/schema.sql), [db.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/db.py), [records.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/records.py).

### Vertex AI

Vertex AI supplies the three model services: text generation for organization, analysis, discussion and tag suggestions; embeddings for dream and note vectors and for search queries; and image generation for scene images. Only the backend calls it, with OAuth credentials that never reach the phone, and only with context that has passed the permission checks above. Photos are not text-analysis sources. The model names are deployment settings, and calls are counted against a per-user daily allowance.

Code: [providers.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/providers.py), [config.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/config.py).

## 3. Design choices

SwiftUI keeps screen state with native interaction code; the HTML prototype remains a study artifact. One backend process and direct SQLite transactions fit the course prototype and keep ownership and revision checks explicit. Local drafts protect interrupted capture, while source-first saves let users continue before AI finishes.

Server-side provider calls centralize credentials and permission-aware context. On-device speech avoids a server recording lifecycle. Separating source records, AI interpretations and creative images prevents generated details from silently becoming evidence. Weekly check-ins, image editing, video and a visible multi-role discussion panel remain outside the implemented flow.

## 4. Processing and implementation reference

![Source save, queued AI work, revision check, output persistence and screen refresh](https://raw.githubusercontent.com/wiki/ShuttleCode-DreamLog/ShuttleCode/images/final-doc/processing.png)

The diagram follows one save through the blocks above, in order: the source record is stored, AI work is queued, the worker rechecks revision and permission, the output is saved, and the waiting screen refreshes. The Persistent task worker section explains each step.

Code: [tasks.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/tasks.py), [db.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/db.py), [schema.sql](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/schema.sql), [config.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/config.py), [main.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/main.py), [APIClient.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/APIClient.swift).

| Feature | API entry point |
| --- | --- |
| Registration / sign-in | `POST /v1/accounts`, `POST /v1/sessions` |
| User settings / whole-journal deletion | `GET/PUT/DELETE /v1/me` |
| Profile | `GET/PUT /v1/me/profile` |
| Dreams, filters and search | `/v1/dreams`, `/v1/dreams/{id}`, `/v1/dreams/search`, `/v1/tags` |
| Tags and suggestions | `/v1/tag-library`, `/v1/tag-library/suggestions`, `/v1/dreams/{id}/tags` |
| Permissions / corrections | `/v1/dreams/{id}/permissions`, `/corrections` |
| Analysis / note choices | `/v1/dreams/{id}/analysis`, `/analysis/refresh`, `/analysis/notes/{memory_id}` |
| Discussion | `/v1/dreams/{id}/conversation`, `/conversation/messages`, `/conversation/restart`, `/conversation/memories/{memory_id}`, `/conversation/messages/{message_id}/fact` |
| Notes / photos | `/v1/memories`, `/v1/memories/search`, `/v1/memories/{id}/photos/{photo_id}` |
| Patterns / membership | `/v1/patterns`, `/v1/patterns/groups`, group `/label`, `/dismiss`, `/split`, `/dreams` and DELETE routes |
| Images / preview | `/v1/dreams/{id}/visuals`, `/visuals/{visual_id}`, `/visuals/favorite` |
| Task updates / retry | `/v1/tasks/changes`, `/v1/tasks/{id}/retry` |

See [API contracts](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/docs/API.md) for payloads and [route registration](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/main.py) for methods. The [schema](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/schema.sql) defines source, derived-state and ownership relationships; [migrations](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/db.py) preserve earlier journals through v16.
