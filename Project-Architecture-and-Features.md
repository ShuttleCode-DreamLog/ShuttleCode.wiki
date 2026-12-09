# Project Architecture and Features

## 1. Elevator pitch

DreamLog helps users capture dreams before details fade, revisit them and explore connections with life events. Typed or dictated accounts become a searchable journal with summaries, source-linked reflection and recurring patterns. Scene images provide creative interpretations. Users control AI access and can delete individual records or the whole journal.

## 2. Engine architecture

![DreamLog engine: phone, HTTPS backend, SQLite and Vertex AI](https://raw.githubusercontent.com/wiki/ShuttleCode-DreamLog/ShuttleCode/images/final-doc/engine.png)

The native SwiftUI app sends authenticated HTTPS requests to Starlette on Granian. SQLite stores source records and derived results; an in-process worker performs background AI tasks. Only the backend calls Vertex AI. Speech recognition runs on the phone and produces ordinary editable text.

This page describes source [`42da6a2`](https://github.com/ShuttleCode-DreamLog/ShuttleCode/commit/42da6a2), with schema v16. [[Code Review]] and [[Team Roster]] map all 19 Skeletal and nine MVP cards to their owners. [[Getting Started]] covers local setup.

### Capture, journal and tags

The editor keeps meaningful text in local SQLite drafts and commits through a stable UUID and `base_revision`. Failed saves retain input; uncertain saves reconcile before retrying, and queued drafts resend on reload. An untouched empty composer creates no journal entry. Apple’s `SpeechAnalyzer` writes recognized speech into the same editor without saving or uploading audio.

Saving a new text revision schedules organization after the source has been stored. AI supplies a title, summary and up to five matching labels from the user’s existing tag library; it preserves user-written titles and cannot invent library entries. Users can create, rename, delete and attach tags. Suggested tags require explicit saving; regeneration sends requirements and library labels, not dream text. Creating a library tag also queues a retag pass over organized dreams; it adds suitable matches without changing titles, summaries or analyses, and respects removed tags. Journal browsing combines date, mood and tag filters with semantic search and text fallback.

Code: [DreamModel.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/DreamModel.swift), [LocalStore.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/LocalStore.swift), [Dictation.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/Dictation.swift), [dreams.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/dreams.py), [tag_library.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/tag_library.py).

### Analysis and discussion

Analysis uses the current dream and eligible context. The history switch controls use of life notes and earlier dreams, with item permissions providing additional restrictions. Recent notes are selected automatically; users can add or remove notes for the next analysis. Vector retrieval shortlists earlier dreams, and model selection chooses up to three for cited comparison. Source identities and revisions are retained so users can inspect the evidence and recognize outdated output.

Discussion streams replies over SSE and stores the conversation. Start afresh deletes the conversation messages. The composer can attach a life note to the discussion. A New fact card offers an AI-written sentence for Life notes; a New detail card offers the user’s words for the dream or a life note. Both open editors for explicit saving; neither changes Settings Profile fields. Updating analysis starts discussion afresh.

Code: [analysis.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/analysis.py), [discussion.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/discussion.py), [streams.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/streams.py), [DreamDetail.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/DreamDetail.swift), [Discussion.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/Discussion.swift).

### Life notes and Profile

Life notes store text, dates, ongoing status, AI permission and up to five JPEG/PNG photos. Saving is explicit, and unsaved input remains in the open editor. Eligible note text can inform analysis; photos are not text-analysis sources. Note changes invalidate dependent output, and search ranks notes by meaning with a text fallback. Profile uses a separate string dictionary and does not automatically enter AI context.

Code: [memories.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/memories.py), [photos.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/photos.py), [profiles.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/profiles.py), [NoteModels.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/NoteModels.swift).

### Patterns

Revision-aware indexing creates vectors and occurrences; matching and finding refresh maintain groups with supporting dream evidence. The Garden and list display these shared backend results. Automatic recurring groups require three supporting dreams; related and manually created groups use a two-dream minimum. Counts describe recorded evidence, not the user’s actual dream frequency.

Users can create a group, rename it, add or remove supporting dreams, or split selected dreams into a separate group. Dismiss hides the group and records its dismissal so it is not offered again; its dreams remain. These corrections preserve the original accounts and constrain later grouping.

Code: [patterns.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/patterns.py), [PatternsView.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/PatternsView.swift).

### Scene images

A visual request contains an editable scene, stable request UUID and source revision. The server queues generation and retains each result with its prompt, model and source revision. Saved images can be reopened, deleted or selected as the dream preview without another generation request. Generated images remain separate from factual dream evidence.

Same-ID retries are idempotent. An uncertain provider dispatch requires explicit retry instead of automatically making another potentially billable request. Permission changes and deletion prevent late results from restoring content.

Code: [visuals.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/visuals.py), [Visuals.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/Visuals.swift), [providers.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/providers.py).

### Identity, privacy and deletion

After privacy acknowledgment, email/password registration or sign-in returns an account UUID. It lives in device-only, nonsynchronized Keychain and accompanies authenticated requests as a Bearer credential. Passwords are stored as salted scrypt hashes on the server. The backend resolves that identity and checks record ownership; a body-supplied owner is never sufficient. Keychain failure stops startup instead of creating a fallback identity.

The first-launch notice gates ordinary API calls. Version or text changes require renewed acknowledgment, and Settings reads the same six privacy sections. Launch fetches user settings and may align phone timezone/reminder fields once while preserving the server’s history choice. Sign out clears this phone’s data while preserving the server account. Deletion cancels requests, deletes the account and server journal, then clears local storage, preferences and identity. Both return to the privacy and sign-in flow. Failure remains retryable; erasing only the phone does not claim server deletion.

Code: [accounts.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/accounts.py), [Identity.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/Identity.swift), [PrivacyNotice.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/PrivacyNotice.swift), [AppModel.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/AppModel.swift), [web.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/web.py), [records.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/records.py).

## 3. Design choices

SwiftUI keeps screen state with native interaction code; the HTML prototype remains a study artifact. One backend process and direct SQLite transactions fit the course prototype and keep ownership and revision checks explicit. Local drafts protect interrupted capture, while source-first saves let users continue before AI finishes.

Server-side provider calls centralize credentials and permission-aware context. On-device speech avoids a server recording lifecycle. Separating source records, AI interpretations and creative images prevents generated details from silently becoming evidence. Weekly check-ins, image editing, video and a visible multi-role discussion panel remain outside the implemented flow.

## 4. Processing and implementation reference

![Source save, queued AI work, revision check, output persistence and screen refresh](https://raw.githubusercontent.com/wiki/ShuttleCode-DreamLog/ShuttleCode/images/final-doc/processing.png)

Background work stores its status in SQLite. Before attaching a result, the worker rechecks source revision and permission; deleted or obsolete inputs cannot regain a current output. Task-change SSE events refresh waiting screens without a polling timer. Failed AI work leaves the saved account readable.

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
