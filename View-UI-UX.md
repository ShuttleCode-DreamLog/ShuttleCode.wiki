# View UI/UX

Current implementation baseline: [`4ffed0c`](https://github.com/ShuttleCode-DreamLog/ShuttleCode/commit/4ffed0c) on `main`, inspected 8 December 2026; backend SQLite schema v12. DreamLog is a native SwiftUI app. Its current interface supports capture, review, personal reflection, recurring patterns and life context.

## 1. Design evolution and evidence

Exhibit E-DA records the original interaction rationale and 19 Skeletal / nine MVP StoryMap cards. Exhibit E-DB specifies the original eight integrated screen specifications, S01–S08. These are the design baseline; the later clickable HTML prototype was used for the 26-task usability study. The current interface incorporates selected changes from that study and the implementation decisions below.

Sources: [Final UIUX presentation](https://docs.google.com/presentation/d/1RLcQTLIG8DcYC0CCPx4fzDN3INxJGl8yOjgIWnNuqoU/edit) (current flows: slides 4–9; study and findings: 11–15; redesign: 16), [Usability study and recordings](https://docs.google.com/presentation/d/1Sjds1BjjE0WT7DeOq2dktJTmPLIn8yRie0irBqiEUpk/edit), and the [interactive study prototype](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/DreamLog_User_Test.html). The synthesis connects the original design rationale to the test findings and current implementation.

The study involved five iPhone users with no dedicated dream-app experience, using think-aloud tasks, tap counts, task outcomes, SUS and debriefs. Reported mean SUS was 88.5; mean taps per session were 99 against a design optimum of 69. Participants distinguished the bottom tabs, appreciated capture autosave once noticed, and responded positively to the garden/journal presentation. These are results for the tested prototype, not a post-change evaluation of the native application.

### Findings and design decisions

| Evidence | Decision and rationale | Current implementation / next design |
| --- | --- | --- |
| T03: title rename took 4.2 taps against 2 expected; reported success 80%. Users missed the pencil and edited the body. | Keep title and text editing discoverable together. | The dream editor contains both, with title editing in the header. A labeled Edit action opens the editor; Cancel and Save dream appear together at the bottom. |
| T04: four of five participants scrolled instead of using search. | Keep search beside the list and its filters. | Journal search and the date/mood/tag filter act on the journal; Life notes also supports search by meaning. |
| T09: Annotate was confused with Notes; 6.4 taps against 2 expected. | Remove Annotate and keep dated Life notes as a distinct destination. | Life notes has its own tab, Add note action and shared read/edit form. |
| T11: the chat attachment + was difficult to find; 7.2 taps against 4 expected. T12: “fact” was unclear. | Provide explicit message actions and require review before saving copied content. | User messages offer Add to dream and Remember in profile. These open editors; the latter creates a Life note. Manual attachment of a chosen note to a turn is not a current flow. |
| T23: chosen-note analysis took 12.2 taps against 6 expected; reported success 40%. | Put supporting context beside Analysis instead of under More. | Supporting life notes opens the sources actually used. The source sheet supports adding/removing life notes and undoing choices for the next Update Analysis. |
| T24–T25 and debrief: item exclusions and long detail pages were difficult to navigate. | Remove More, fold sections, allow section arrangement, and keep AI use visible as a section. | Dream detail supports folding and Arrange sections; AI use stays last. Delete Dream remains near the date at the top. |
| Debrief: pattern rename and split were difficult. | Place corrections beside supporting evidence. | Pattern detail exposes Rename, Split and Dismiss; Supporting dreams handles individual membership changes. Dismiss deletes the group and retains its dreams. |
| T21: adding a life note took 6 taps against 3 expected; debrief reported inconsistent editing. | Use clear Add/Edit and explicit handling of unsaved work. | Notes use read/edit modes and Save and close / Discard / Keep editing. Existing-note Edit opens the shared editor as a sheet. |
| T13–T14: image keeping and preview selection caused confusion. | Plan a unified scene → generate → keep → preview flow. | Visuals retains generated results and exposes Set as dream preview and Delete image beside each result. It has no separate Keep step. |

The design keeps original writing separate from AI interpretation, uses tentative language, and asks users to review content copied from discussion. Source visibility supports inspection of the supplied context; it does not establish the psychological truth of an interpretation.

### Original screen families and later implementation

The [original eight-page E-DB exhibit](files/04_Exhibit_E-DB.pdf) preserves the source artwork. Its screen families connect capture (S02), the journal (S01), dream interpretation and sources (S03), discussion (S04), creative visuals (S05), patterns (S06), life context (S07) and settings/privacy (S08). The native design keeps these responsibilities but adds a Home entry point and contextual creation. E-DA’s static eight-screen prototype and five scored E-TA tasks precede the later clickable HTML study with T01–T26; the two studies are distinct design stages. The findings above belong to the later study, and no post-redesign success improvement is claimed.

## 2. Navigation and current flows

First launch → acknowledge Privacy → Home. A notice version or text change requires acknowledgment again. A prior acknowledgment enables Delete my journal on the renewed notice. Ordinary API requests remain gated until acknowledgment.

Home links to the latest dream, Garden patterns and Type a dream. The four bottom destinations are Journal, Pattern, Life notes and Settings. The center + is contextual: it adds a life note on Life notes, a pattern on Pattern, and a dream elsewhere. Back returns to the preceding context; Home and tab taps switch destinations.

```mermaid
flowchart TD
  Privacy[Privacy notice] -->|Acknowledge| Home
  Home --> Journal
  Home --> Pattern
  Journal --> Detail[Dream detail]
  Journal --> Editor[Dream editor]
  Editor --> Voice[On-device dictation]
  Voice --> Editor
  Detail --> Analysis[Analysis and source choices]
  Detail --> Discussion
  Detail --> Visuals[Generate, view, preview or delete image]
  Discussion --> Editor
  Discussion --> Note[Life note editor]
  Life[Life notes] --> Note
  Pattern --> Group[Pattern detail and supporting dreams]
  Settings --> Delete[Delete my journal]
  Delete --> Privacy
```

| Flow | Entry, actions and return |
| --- | --- |
| A · Record and browse | Home / + → Dream editor → Save dream or Back attempts save → originating screen. Journal → search/filter → saved dream detail; a local draft opens its editor. |
| B · Reflect and discuss | Dream detail → read Summary/Analysis; Supporting life notes → source sheet → source record; Conversation analysis → streamed discussion → optional handoff to dream or note editor. Update Analysis replaces the analysis and starts discussion afresh after confirmation when appropriate. |
| C · Patterns | Pattern tab / Home Garden → Pattern detail → supporting dream, rename, add/remove supporting dreams, split or dismiss the group. Corrections change grouping, not original dream text. |
| D · Life context | Life notes → existing note in read mode → Edit; Add note or Remember in profile → new editor. Save is explicit; closing unsaved work offers Save and close, Discard or Keep editing. |
| F · Visuals | Dream detail → Visuals → review/edit scene → Generate image → saved result → Set as dream preview or Delete image. No image action modifies the remembered account. |
| E · Privacy | Settings → history permission, Profile, Privacy or Delete my journal. Whole-journal deletion confirms server deletion before normal local cleanup and a fresh identity. |

[Download the 11 November interactive flow map](https://github.com/ShuttleCode-DreamLog/ShuttleCode/wiki/files/DreamLog_Flow_Map.html) and open it locally to inspect nodes, screenshots, APIs and code paths. That downloadable map records the earlier interface. The current navigation is shown above; the source-linked descriptions below describe the December implementation.

## 3. Screen-by-screen implementation contract

The screenshots below are retained from the **11 November 2026** native build in iOS Simulator on an isolated local database. They illustrate the earlier screen layout; the accompanying prose and current flow diagram describe the December implementation, including controls introduced after these captures. Records, analyses and discussion examples are seeded sample data, not live cloud AI validation. Original E-DB screen families are mapped to their current counterparts below: S01 → Home/Journal; S02 → Dream editor; S03 → Dream detail/sources; S04 → Discussion; S05 → Visuals; S06 → Patterns/detail/Garden; S07 → Life notes/editor; S08 → Privacy/Settings/Profile.

### Launch & privacy

Read or create the device UUID in Keychain and open LocalStore. There is no account sign-in screen. Show PrivacyNotice until the current notice version is acknowledged; ordinary API requests require acknowledgment. Startup errors offer retry. A pending deletion opens the dedicated deletion screen.

[[images/view-ui-ux/screens/launch.png|width=300|alt=Launch & privacy 11 November native screen]]

Implementation: [ios/DreamLog/AppModel.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/ios/DreamLog/AppModel.swift), [ios/DreamLog/Identity.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/ios/DreamLog/Identity.swift), [ios/DreamLog/PrivacyNotice.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/ios/DreamLog/PrivacyNotice.swift).

### Home

The app opens on Home. The latest dream card opens Dream detail. Garden bubbles come from backend pattern findings and open Pattern detail. Type a dream opens a new dream editor.

[[images/view-ui-ux/screens/home.png|width=300|alt=Home 11 November native screen]]

Implementation: [ios/DreamLog/Home.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/ios/DreamLog/Home.swift).

### Bottom navigation

Journal, Pattern, Life notes and Settings are the four navigation tabs. The center + opens Add life note on Life notes, Add pattern on Pattern, and Add dream elsewhere, making creation match the active destination. The editor sheet has its own navigation. Successful Save dream closes it, refreshes data and returns to the previous screen.

[[images/view-ui-ux/screens/shell.png|width=300|alt=Bottom navigation 11 November native screen]]

Implementation: [ios/DreamLog/RootView.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/ios/DreamLog/RootView.swift), [ios/DreamLog/Shell.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/ios/DreamLog/Shell.swift).

### Dream editor

Meaningful input persists as SQLite drafts on the phone; an untouched empty composer creates no row. Save dream and Back attempt a server save; leaving the editor or backgrounding also attempts saving. Edit title and body together. Cancel resolves unsaved work through Save and close, Discard or Keep editing. Unconfirmed requests, conflicts, limits and save failures preserve the draft. Create dreams, edit existing dreams or append discussion text. The microphone transcribes on the phone into the same text field. Confirm/Keyboard keeps recognized text; Cancel restores the text from before dictation. Audio is neither retained nor uploaded.

[[images/view-ui-ux/screens/capture.png|width=300|alt=Dream editor 11 November native screen]]

[[images/view-ui-ux/screens/capture-edit.png|width=300|alt=Dream editor 11 November native screen]]

Implementation: [ios/DreamLog/Dictation.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/ios/DreamLog/Dictation.swift), [ios/DreamLog/DreamEditor.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/ios/DreamLog/DreamEditor.swift), [ios/DreamLog/DreamModel.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/ios/DreamLog/DreamModel.swift), [ios/DreamLog/LocalStore.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/ios/DreamLog/LocalStore.swift).

### Journal

Submitting a query searches the journal. Filter narrows results by tags, mood and dates. Semantic search falls back to text matching when unavailable. Merge server entries with local drafts. Saved entries open Dream detail; drafts needing edits open the editor. Reloading first attempts to resend drafts that have no conflict and are not currently being edited.

[[images/view-ui-ux/screens/journal.png|width=300|alt=Journal 11 November native screen]]

[[images/view-ui-ux/screens/journal-filters.png|width=300|alt=Journal 11 November native screen]]

Implementation: [ios/DreamLog/JournalView.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/ios/DreamLog/JournalView.swift), [ios/DreamLog/JournalModel.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/ios/DreamLog/JournalModel.swift), [backend/dreams.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/backend/dreams.py).

### Dream detail

Read the original text, AI summary and analysis; edit source text and manage tags. The summary remains AI-authored. Collapse or reorder sections. Supporting life notes opens Information used. Control AI permissions for each dream. Update Analysis replaces the analysis and starts its discussion afresh. Deletion requires confirmation.

[[images/view-ui-ux/screens/detail.png|width=300|alt=Dream detail 11 November native screen]]

Implementation: [ios/DreamLog/DreamDetail.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/ios/DreamLog/DreamDetail.swift), [backend/dreams.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/backend/dreams.py), [backend/analysis.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/backend/analysis.py).

### Tag library

Open the tag selection sheet from the editor or Dream detail. Creating, renaming and deleting affect the shared tag library. Deleting a tag removes it from every dream that uses it. Editor selections save with the dream; detail selections use the separate tags endpoint. Automatic tags are selected only from the existing library. Suggested starter labels require explicit Save; Regenerate suggestions sends requirements and labels, without dream content, only after confirmation.

[[images/view-ui-ux/screens/tags.png|width=300|alt=Tag library 11 November native screen]]

Implementation: [ios/DreamLog/TagLibrary.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/ios/DreamLog/TagLibrary.swift), [backend/tag_library.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/backend/tag_library.py).

### Discussion

Send a question and receive the reply over SSE. Show sources, failures and in-progress states. Start afresh keeps earlier messages visible but excludes them from future AI requests. Each user message offers Add to dream and Remember in profile. These open the dream editor and a new life note respectively; the user must finish saving.

[[images/view-ui-ux/screens/conv.png|width=300|alt=Discussion 11 November native screen]]

[[images/view-ui-ux/screens/editor-from-discussion.png|width=300|alt=Discussion 11 November native screen]]

Implementation: [ios/DreamLog/Discussion.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/ios/DreamLog/Discussion.swift), [backend/discussion.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/backend/discussion.py), [backend/streams.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/backend/streams.py).

### Patterns

Load discovered recurring patterns with supporting-dream counts, periods and trends. A finding or bubble opens Pattern detail. Examples can open Dream detail. Handle loading failures, insufficient history, unavailable vectors and task retries. The contextual + opens Add pattern, where a label and at least two dreams create a group.

[[images/view-ui-ux/screens/patterns.png|width=300|alt=Patterns 11 November native screen]]

[[images/view-ui-ux/screens/patterns-garden.png|width=300|alt=Patterns 11 November native screen]]

Implementation: [ios/DreamLog/PatternsView.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/ios/DreamLog/PatternsView.swift), [backend/patterns.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/backend/patterns.py).

### Pattern detail

Rename a pattern or restore its generated name. Dismiss confirms deletion of the whole pattern and leaves its dreams in the journal. Supporting dreams provides separate add/remove membership controls. Split moves selected dreams into a group and preserves separation constraints. Supporting dreams link to their details.

[[images/view-ui-ux/screens/pattern.png|width=300|alt=Pattern detail 11 November native screen]]

[[images/view-ui-ux/screens/pattern-controls.png|width=300|alt=Pattern detail 11 November native screen]]

Implementation: [ios/DreamLog/PatternsView.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/ios/DreamLog/PatternsView.swift), [backend/patterns.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/backend/patterns.py).

### Information used

Inspect the sources actually used by the analysis. Available sources link to their dream or life note. The backend selects eligible recent notes and relevant earlier dreams. The source sheet lets users add/remove life notes and undo a choice; changes take effect on Update Analysis. A note remains subject to its AI permission and the global history switch. Source changes mark analyses outdated and discussions stale. Exclusion or deletion cleans up dependent content.

[[images/view-ui-ux/screens/sources.png|width=300|alt=Information used 11 November native screen]]

Implementation: [ios/DreamLog/DreamDetail.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/ios/DreamLog/DreamDetail.swift), [backend/analysis.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/backend/analysis.py), [backend/records.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/backend/records.py).

### Life notes

Search and filter ongoing notes. The contextual + opens Add life note. Selecting an existing note opens NoteEditorView in reading mode. Semantic search falls back to title and body matching when unavailable.

[[images/view-ui-ux/screens/notes.png|width=300|alt=Life notes 11 November native screen]]

Implementation: [ios/DreamLog/NotesView.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/ios/DreamLog/NotesView.swift), [backend/memories.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/backend/memories.py).

### Settings / Profile

Use life notes and earlier dreams controls historical context globally. Edit, add or remove profile fields and choose Save profile. Profile fields are not automatically included in AI context. Privacy shows the same notice as first launch. Delete my journal clears the entire journal.

[[images/view-ui-ux/screens/settings.png|width=300|alt=Settings / Profile 11 November native screen]]

[[images/view-ui-ux/screens/profile.png|width=300|alt=Settings / Profile 11 November native screen]]

Implementation: [ios/DreamLog/Settings.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/ios/DreamLog/Settings.swift), [ios/DreamLog/ProfileSettings.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/ios/DreamLog/ProfileSettings.swift), [backend/profiles.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/backend/profiles.py).

### Visuals

Visuals keeps the scene, request state and generated results together, addressing the study’s difficulty connecting generation, keeping and preview choice. The scene starts with the saved dream text and remains editable. Generate image starts one request; completed images remain available after reopening the app. Each image is labeled as an AI-generated creative interpretation, and results based on earlier dream revisions are identified. Set as dream preview uses a saved image without another generation call. Delete image confirms removal and cancels pending generation; retrying uncertain generation warns that it can consume another image allowance.

Implementation: [Visuals.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/ios/DreamLog/Visuals.swift), [visuals.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/backend/visuals.py), [JournalView.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/ios/DreamLog/JournalView.swift).

### Delete journal

After confirmation, cancel active requests, persist the pending-deletion state and call DELETE /v1/me. On success, clear local drafts, caches, preferences, notifications and Keychain identity, then start a new journal. Failures offer retry. Erase this phone only requires another confirmation and does not confirm server deletion. Cancel appears only when cancellation is allowed.

[[images/view-ui-ux/screens/delete.png|width=300|alt=Delete journal 11 November native screen]]

Implementation: [ios/DreamLog/AppModel.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/ios/DreamLog/AppModel.swift), [ios/DreamLog/Settings.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/ios/DreamLog/Settings.swift), [backend/records.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/backend/records.py).

### Life note / Note editor

Existing notes open in reading mode; Edit enables changes. New notes open in editing mode. Fields include title, text, date, ongoing status and AI permission. Save note explicitly saves changes. Closing an unsaved note offers Save and close, Discard or Keep editing. Upload, view and remove photos; photo-only notes are supported. Unsubmitted text and photos remain in editor memory and do not use the dream-draft resend queue.

[[images/view-ui-ux/screens/note.png|width=300|alt=Life note / Note editor 11 November native screen]]

[[images/view-ui-ux/screens/editor.png|width=300|alt=Life note / Note editor 11 November native screen]]

Implementation: [ios/DreamLog/NotesView.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/ios/DreamLog/NotesView.swift), [ios/DreamLog/NoteModels.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/ios/DreamLog/NoteModels.swift), [backend/memories.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/backend/memories.py), [backend/photos.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/backend/photos.py).

## 4. Saving, processing and recovery

Dream input persists to local SQLite drafts. Saving uses a stable entry ID and revision checks; failed or uncertain requests retain input. Eligible queued drafts resend during reload/reconnection; conflicting drafts require a user decision. Discard restores the editor session’s starting content. Notes use explicit saves and keep unsubmitted input/photos in the open editor, not the dream resend queue.

The engine data/control diagram is maintained in [[Project Architecture and Features]], including on-device speech, source storage, provider work and task-change notifications.

The server stores records before AI work. Revision-keyed tasks organize text, analyze eligible context and maintain patterns. Discussion uses request-driven SSE. The app loads on open, foreground and refresh; while work is pending, task-change SSE events trigger reloads without a polling timer. AI failure leaves the source record readable; errors offer the appropriate retry. Excluded/deleted sources cannot be reused as current context, and source revisions can mark derived results outdated or conversations stale.

Recovery keeps source input separate from asynchronous results: a failed save retains writing, while a failed AI request leaves the saved account readable.

| State | Visible behavior and recovery |
| --- | --- |
| Empty journal / insufficient patterns | Offer capture; patterns require supporting eligible dreams rather than invented findings. |
| No search matches | Keep query/filter controls available for adjustment. |
| Save failure / conflict | Preserve the dream draft; show failure or conflict choices. Notes retain editor input and show a save error. |
| AI waiting / failed / outdated | Distinguish processing from saved text; show task state and retry or Update Analysis as applicable. |
| Permission change | Saved writing remains readable; eligible sources and derived outputs follow current permissions. |
| Keychain / startup failure | Offer retry; never substitute a temporary user identity. |
| Journal deletion failure | Keep pending deletion recoverable. Retry server deletion; Erase this phone only requires separate confirmation and does not claim server deletion. |

## 5. Scope and presentation rules

The current implementation supports typed and dictated capture, drafts, journal/search/filters, AI organization, source-aware analysis and discussion, library tags, pattern creation/corrections, life notes/photos/search, Profile, image generation and preview selection, privacy and deletion. Visible multi-role discussion controls, image editing, video and weekly check-ins remain outside the implemented flow. A prototype control or sample task result does not establish a native implementation.

Use the current shared SwiftUI theme and shell, readable labels, scrollable content, destructive confirmations and status text alongside color. Keep primary content first and contextual actions beside it. Reuse editors for creation and editing, retain navigation context, and preserve input on failure. [[Project Architecture and Features]] defines backend contracts; [[Code Review]] maps implementation responsibilities.
