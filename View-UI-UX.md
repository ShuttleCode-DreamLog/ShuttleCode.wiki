# View UI/UX

DreamLog's UI flow map, taken from the current app and backend (code baseline `99f5e65` on `main`, SQLite schema v8). The screenshots come from an app built from the current code and run in the iOS Simulator against an isolated local test database. Dreams, analyses, discussions and patterns are seeded examples, not real user data or live cloud AI output.

The interactive version, where each node opens larger screenshots, its APIs and source files, is [DreamLog_Flow_Map.html](https://github.com/ShuttleCode-DreamLog/ShuttleCode/wiki/files/DreamLog_Flow_Map.html). Download it and open it in a browser.

Arrows represent navigation, requests or processing dependencies. Backend arrows do not imply unconditional sequential execution.

## 1. Screen navigation

First launch → Privacy acknowledgment → Home. Switch between four tabs; editors open in separate sheets.

[[images/view-ui-ux/flow-1-screen-navigation.png|alt=DreamLog screen navigation flow map]]

| Screen | Contents | Behavior |
| --- | --- | --- |
| Launch & privacy | Device identity · Local drafts | Read or create the device UUID in Keychain and open LocalStore. There is no account sign-in screen. The privacy notice stays until the current notice version is acknowledged; ordinary API requests require acknowledgment. |
| Home | Latest dream · Garden | The app opens on Home. The latest dream card opens Dream detail. |
| Bottom navigation | Four tabs + Add dream | Journal, Pattern, Life notes and Settings are the four navigation tabs. |
| Dream editor | Text · Date · Mood · Tags | Input changes persist as SQLite drafts on the phone. Done and Back attempt a server save; leaving the editor or backgrounding the app also attempts to save. |
| Journal | Pagination · Search · Filters | Submitting a query searches the journal. Filter narrows results by tags, mood and dates. Semantic search falls back to text matching when unavailable. |
| Dream detail | Summary · Analysis · Sources | Read the original text, AI summary and analysis; edit text and manage custom tags. |
| Tag library | Select · Create · Rename · Delete | Open the tag selection sheet from the editor or Dream detail. |
| Discussion | Streaming replies · Start afresh | Send a question and receive the reply over SSE. Show sources, failures and in-progress states. |
| Patterns | Garden · Findings list | Load discovered recurring patterns with supporting-dream counts, periods and trends. |
| Pattern detail | Rename · Dismiss · Split | Rename a pattern or restore its generated name. |
| Information used | Referenced dreams / Life notes | Inspect the sources actually used by the analysis. Available sources link to their dream or life note. |
| Life notes | Search · Ongoing · Add note | Search and filter ongoing notes. Add note is a separate button in the list. |
| Settings / Profile | History · Profile · Privacy | Use life notes and earlier dreams controls historical context globally. |
| Delete journal | Server deletion → Local cleanup | After confirmation, cancel active requests, persist the pending-deletion state and call `DELETE /v1/me`. |
| Life note / Note editor | Explicit save · Photos · AI use | Existing notes open in reading mode; Edit enables changes. New notes open in editing mode. Fields include title, text, date, ongoing status and AI permission. |

## 2. Backend & AI

The server saves records before asynchronous AI processing. Discussion and search are driven directly by requests.

[[images/view-ui-ux/flow-2-backend-ai.png|alt=DreamLog backend and AI flow map]]

| Node | Contents | Behavior |
| --- | --- | --- |
| SwiftUI → APIClient | HTTPS JSON / SSE · Bearer UUID | Requests require privacy acknowledgment. The endpoint comes from `DreamLogServerURL` in Info.plist. |
| Starlette / Granian | Authentication · Ownership · Validation | `main.py` registers routes; `web.py` resolves device identity and validates requests. |
| SQLite / schema v8 | Records · Sources · Tasks · Vectors | Transactions store dreams, memories, profiles, the tag library, photos, conversations, outputs and source references. |
| Persistent task queue | waiting → running → completed | Saving a new dream or text revision schedules processing in the same transaction and wakes the worker after commit. Saving does not wait for AI. |
| organize | Summary · Title · AI tags | Scheduled only when text is ready and `allow_analysis` is enabled. Deduplicated by dream revision. |
| Context selection | Current dream + Eligible history | Includes the current dream and its summary. When global `use_history` is off, life notes and earlier dreams are left out. |
| analyze | Structured analysis · Citations | Scheduled after organization ends, according to `allow_analysis`. Saves the analysis output and its sources. |
| Vertex AI / Gemini | Text · Streaming · Embeddings | Only the backend holds provider configuration and calls AI services. The app does not call the provider directly. |
| Index → Match patterns | Vectors → Occurrences → Groups | With `allow_patterns` enabled, indexing runs after organization ends. If analysis is off, indexing can run immediately for search. |
| refresh_findings | Patterns / Home Garden | Aggregates groups, supporting dreams, periods and trends. `GET /v1/patterns` returns findings. |
| Discussion SSE | User message → Context → Reply | Discussion uses request-driven streaming generation rather than the organize/analyze background task chain. |
| Dream / note search | Vector ranking → Text fallback | Dream search combines date, mood and tag filters with dream vectors. |

## 3. Failures & recovery

Network errors, revision conflicts, AI task failures, invalidated sources and journal deletion have distinct recovery flows.

[[images/view-ui-ux/flow-3-failures-recovery.png|alt=DreamLog failures and recovery flow map]]

| Node | Contents | Behavior |
| --- | --- | --- |
| Dream save failure | Persistent local draft retained | Input is saved to LocalStore first. Network failures do not discard drafts. |
| Reconnect / Reload | Resend eligible drafts in order | Reconnection and foreground refresh trigger reloads. `JournalModel.load` calls `sendQueued` first. |
| 409 / Missing record | Choose how to preserve text | After reloading a conflict, choose Keep both, Use my text or Use stored text. |
| AI task failure | Keep records · Show task errors | Ordinary temporary errors retry after 15 and 60 seconds; `rate_limited` and `provider_config` use 60 and 300 seconds. |
| Source / Permission changes | Outdated · Stale · Cleanup | Text or source changes mark dependent analyses outdated and discussions stale. A new text revision starts new processing. |
| Reanalyze / Restart | Select currently eligible sources | The user chooses Update Analysis or Start afresh, selecting eligible context again. |
| Debug network & TLS | The local backend must be running | Debug builds use `https://127.0.0.1:8443`; Release builds use `https://34.66.84.214`. |
| Journal deletion failure | Persist pending deletion · Retry | In-flight requests are cancelled before deletion to prevent concurrent writes. |
| Local erase / New identity | Track server deletion separately | Normal flow: server deletion succeeds → local cleanup → new Keychain identity → privacy acknowledgment. |

## Changes from the earlier prototype

The center + always adds a dream. Garden bubbles open Pattern detail. Remember in profile creates a life note. Voice capture, AI image/video generation, image versions or cover selection, and manual pattern creation do not yet have complete app flows.

## Implementation coverage

| Implemented | Current limits |
| --- | --- |
| Text dreams, draft resend, tag library and semantic search | Local persistence primarily covers dream drafts, not a complete offline database mirror. Voice has only partial placeholder fields. |
| Summaries, analyses, SSE discussion, source tracking and permissions | AI calls require a running backend and provider configuration. End-to-end image and video generation flows are not available. |
| Patterns, rename, dismiss and split | The backend discovers patterns. The center + does not create them. Dismiss removes a particular supporting dream from a pattern. |
| Life notes, photos, profile and whole-journal deletion | Notes require explicit saving. Photos are not text sources for the current analysis. Profile and life notes use separate storage. |
