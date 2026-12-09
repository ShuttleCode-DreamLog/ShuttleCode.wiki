# View UI/UX

## UI/UX flow map

![DreamLog navigation from privacy acknowledgment to the main screens](https://raw.githubusercontent.com/wiki/ShuttleCode-DreamLog/ShuttleCode/images/final-doc/navigation.png)

DreamLog opens on Home after privacy acknowledgment and account sign-in. Journal, Pattern, Life notes and Settings are the bottom destinations. The center + creates a note on Life notes, a group on Pattern and a dream elsewhere. Back returns to the previous context.

The screenshots below were captured on **9 December 2026 from native app source [`42da6a2`](https://github.com/ShuttleCode-DreamLog/ShuttleCode/commit/42da6a2)** in an iPhone simulator. Dreams, notes and AI output are seeded demonstration data; these captures show the running interface, not a live-provider evaluation.

## UI/UX design

### Privacy, sign-in and Home

Home offers the latest dream, Garden of patterns and a Hold To Record control. Hold to speak, release to keep the transcript, or slide up and release to cancel; the bottom + opens typed capture. Four distinct tabs keep capture, history and life context accessible; all five study participants found the prototype’s bottom tabs easy to distinguish. The privacy notice appears before ordinary API requests and returns when its text or version changes. A previous acknowledgment enables the deletion exit without accepting new text. The next screen offers email/password sign-in or account creation.

<img src="https://raw.githubusercontent.com/wiki/ShuttleCode-DreamLog/ShuttleCode/images/view-ui-ux/screens-2026-12-09/home.png" width="260" alt="home: native app, 9 December 2026">
<img src="https://raw.githubusercontent.com/wiki/ShuttleCode-DreamLog/ShuttleCode/images/view-ui-ux/screens-2026-12-09/privacy.png" width="260" alt="privacy: native app, 9 December 2026">

<img src="https://raw.githubusercontent.com/wiki/ShuttleCode-DreamLog/ShuttleCode/images/view-ui-ux/screens-2026-12-09/sign-in.png" width="260" alt="sign-in: native app, 9 December 2026">

Code: [Home.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/Home.swift), [RootView.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/RootView.swift), [Shell.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/Shell.swift), [PrivacyNotice.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/PrivacyNotice.swift).

### Journal and dream editor

Journal supports search and date, mood and tag filters. Saved entries open Dream detail; drafts open the editor. Search remains beside the list because four of five prototype participants scrolled instead of using it in T04.

The editor combines title and body behind Edit, with Cancel and Save dream together. T03 title editing took 4.2 taps against 2 expected, motivating a clearer shared editor. Meaningful input persists locally; failed saves retain it. Dictation uses the same on-device pipeline as Home; releasing the recording control keeps the recognized text, while sliding up cancels. Audio is not retained or uploaded.

<img src="https://raw.githubusercontent.com/wiki/ShuttleCode-DreamLog/ShuttleCode/images/view-ui-ux/screens-2026-12-09/journal.png" width="260" alt="journal: native app, 9 December 2026">
<img src="https://raw.githubusercontent.com/wiki/ShuttleCode-DreamLog/ShuttleCode/images/view-ui-ux/screens-2026-12-09/capture-edit.png" width="260" alt="capture-edit: native app, 9 December 2026">

Code: [JournalView.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/JournalView.swift), [JournalModel.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/JournalModel.swift), [DreamEditor.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/DreamEditor.swift), [Dictation.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/Dictation.swift).

### Dream detail, tags and analysis sources

Dream detail separates the original account, tags, AI summary, analysis and permissions. Summary opens expanded; the other sections begin folded and can be rearranged to reduce scrolling. AI use stays last. The summary remains AI-authored. Tags come from the shared library, and new suggested labels require explicit saving before attachment.

Supporting life notes sits beside Analysis because chosen-note analysis in T23 took 12.2 taps against 6 expected, with reported success of 40%. The source sheet links to records used and supports adding/removing notes or undoing a choice for the next Update Analysis. Earlier dreams can appear as cited historical context. Global history and item permissions still apply.

<img src="https://raw.githubusercontent.com/wiki/ShuttleCode-DreamLog/ShuttleCode/images/view-ui-ux/screens-2026-12-09/detail.png" width="260" alt="detail: native app, 9 December 2026">
<img src="https://raw.githubusercontent.com/wiki/ShuttleCode-DreamLog/ShuttleCode/images/view-ui-ux/screens-2026-12-09/sources.png" width="260" alt="sources: native app, 9 December 2026">

Code: [DreamDetail.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/DreamDetail.swift), [TagLibrary.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/TagLibrary.swift), [analysis.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/analysis.py).

### Discussion

Open discussion sits beneath “Discuss about this dream” and streams replies for the current entry. The composer’s + attaches a life note, shown as a removable chip. A New fact card offers a sentence to Add to Life notes; a New detail card offers Add to dream or Add to Life notes. Each opens an editor before saving, and × discards the offer. Start afresh deletes the discussion messages. These explicit controls address the study’s missed attachment action in T11 and confusion over “fact” in T12.

<img src="https://raw.githubusercontent.com/wiki/ShuttleCode-DreamLog/ShuttleCode/images/view-ui-ux/screens-2026-12-09/discussion.png" width="260" alt="discussion: native app, 9 December 2026">

Code: [Discussion.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/Discussion.swift), [discussion.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/discussion.py), [streams.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/streams.py).

### Patterns and Garden

The list and Garden open the same pattern detail, where users inspect supporting dreams and correct a grouping. Rename and Split sit beside the evidence because debriefs identified those actions as difficult. Supporting dreams allows membership changes; Dismiss hides the group without deleting journal entries and prevents it from being offered again. The contextual + creates a named group from at least two dreams.

<img src="https://raw.githubusercontent.com/wiki/ShuttleCode-DreamLog/ShuttleCode/images/view-ui-ux/screens-2026-12-09/patterns-garden.png" width="260" alt="patterns-garden: native app, 9 December 2026">
<img src="https://raw.githubusercontent.com/wiki/ShuttleCode-DreamLog/ShuttleCode/images/view-ui-ux/screens-2026-12-09/pattern-controls.png" width="260" alt="pattern-controls: native app, 9 December 2026">

Code: [PatternsView.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/PatternsView.swift), [Bubbles.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/Bubbles.swift), [patterns.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/patterns.py).

### Life notes

Life notes has a dedicated tab because participants confused the earlier Annotate action with Notes in T09, taking 6.4 taps against 2 expected. Notes support text, dates, ongoing status, photos and AI permission. Existing notes open for reading; Edit opens the shared editor. Save is explicit, and closing modified input offers Save and close, Discard or Keep editing. Unsaved note input remains in the editor rather than the dream-draft queue.

<img src="https://raw.githubusercontent.com/wiki/ShuttleCode-DreamLog/ShuttleCode/images/view-ui-ux/screens-2026-12-09/notes.png" width="260" alt="notes: native app, 9 December 2026">
<img src="https://raw.githubusercontent.com/wiki/ShuttleCode-DreamLog/ShuttleCode/images/view-ui-ux/screens-2026-12-09/editor.png" width="260" alt="editor: native app, 9 December 2026">

Code: [NotesView.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/NotesView.swift), [NoteModels.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/NoteModels.swift), [memories.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/memories.py), [photos.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/photos.py).

### Visuals

![Scene image generation, retained versions, preview selection and deletion](https://raw.githubusercontent.com/wiki/ShuttleCode-DreamLog/ShuttleCode/images/final-doc/visuals.png)

Visuals keeps the scene, generation state and saved results together, addressing the T13–T14 confusion between creating, keeping and choosing an image. The scene starts with editable dream text. Completed images are retained automatically and labeled creative interpretations; there is no separate Keep step. Set as dream preview reuses a saved image. Delete image confirms removal and cancels pending work. Retrying uncertain generation requires confirmation because the previous attempt may already have consumed allowance.

<img src="https://raw.githubusercontent.com/wiki/ShuttleCode-DreamLog/ShuttleCode/images/view-ui-ux/screens-2026-12-09/visuals.png" width="260" alt="visuals: native app, 9 December 2026">

Code: [Visuals.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/Visuals.swift), [visuals.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/visuals.py), [JournalView.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/JournalView.swift).

### Settings and deletion

Settings shows the account email, Sign out, history switch, editable Profile and the same privacy text as first launch. Sign out removes this phone’s copy and retains the server account. Item-level AI controls stay on each dream or note, addressing the study’s confusion between global and individual permissions. Profile fields do not automatically enter AI context.

Delete my journal confirms the scope, deletes the account and server journal, then clears local data and identity before returning to the notice and sign-in flow. Failure offers retry; Erase this phone only is a separate recovery action and does not claim server deletion. Failed edits retain input, and failed AI work leaves the original account readable.

<img src="https://raw.githubusercontent.com/wiki/ShuttleCode-DreamLog/ShuttleCode/images/view-ui-ux/screens-2026-12-09/settings.png" width="260" alt="settings: native app, 9 December 2026">

Code: [Settings.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/Settings.swift), [ProfileSettings.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/ProfileSettings.swift), [AppModel.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/ios/DreamLog/AppModel.swift), [records.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/backend/records.py).

## Usability evidence

The later clickable HTML prototype was tested with five iPhone users through 26 think-aloud tasks, SUS and debriefs. The presentation reports a mean SUS of 88.5 and 99 taps per session against a design optimum of 69. These results describe the tested prototype, not an improvement measured after the redesign.

E-DA’s eight-screen static prototype and five scored E-TA tasks precede that study. The [original E-DB exhibit](https://raw.githubusercontent.com/wiki/ShuttleCode-DreamLog/ShuttleCode/files/04_Exhibit_E-DB.pdf) preserves S01–S08: journal, capture, dream detail, discussion, visuals, patterns, life context and privacy. The native app retains those responsibilities while adding Home and contextual creation.

Sources: [Final UIUX presentation](https://docs.google.com/presentation/d/1RLcQTLIG8DcYC0CCPx4fzDN3INxJGl8yOjgIWnNuqoU/edit) (flows 4–9, findings 11–15, redesign 16), [study and recordings](https://docs.google.com/presentation/d/1Sjds1BjjE0WT7DeOq2dktJTmPLIn8yRie0irBqiEUpk/edit), and [study prototype](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/42da6a2/DreamLog_User_Test.html). [[Project Architecture and Features]] explains the backend behavior behind these screens.
