# View UI/UX — DreamLog

DreamLog is a native iOS app for recording dreams, revisiting their meaning, and exploring connections with everyday life. Start with the current interface below; the later sections explain the usability findings, design evolution, and planned refinements.

- [Current UI/UX and Navigation](#1-current-uiux-and-navigation)
- [Summary of Findings](#2-summary-of-findings)
- [Changes to UIUX Design](#3-changes-to-uiux-design)
- [Design Evolution from E-DB](#4-design-evolution-from-e-db)
- [Planned Design Changes](#5-planned-design-changes)

## 1. Current UI/UX and Navigation

This section describes the documented native implementation at commit `99f5e65`, reviewed November 11. The screenshots show that app. Original prototype screens appear separately in section 4; planned interactions appear in section 5.

### 1.1 Entry points and navigation

First launch opens the Privacy notice. Acknowledge opens Home, whose latest-dream card opens Dream detail, Garden opens a pattern, and Type a dream opens the editor. Journal, Pattern, Life notes, and Settings are the four bottom destinations. The center + always creates a dream; Add note is a separate action in Life notes.

| Privacy notice | Home |
| --- | --- |
| ![Current native Privacy notice](images/view-ui-ux/screens/launch.png) | ![Current native Home](images/view-ui-ux/screens/home.png) |

```mermaid
flowchart TD
  P["Privacy notice"] -->|Acknowledge| H["Home"]
  H -->|Latest dream| D["Dream detail"]
  H -->|Type a dream| E["Dream editor"]
  H -->|Garden| T["Pattern detail"]
  J["Journal"] -->|Open saved dream| D
  J -->|Add dream| E
  D -->|Edit text| E
  D -->|Conversation| C["Discussion"]
  C -->|Add to dream| E
  C -->|Remember in profile| N["Note editor"]
  L["Life notes"] -->|Read or edit| N
  T -->|Supporting dream| D
  D -->|Information used| I["Used sources"]
  I -->|Open source note| N
```

The four tabs switch destinations directly. Back restores the preceding context; editors return to their caller after saving. Settings provides Profile, Privacy, global history permission, and whole-journal deletion. Successful journal deletion returns to the first-launch notice.

### 1.2 Current screens and user journeys

| Flow | Entry screen | Next screen | Transition and return |
| --- | --- | --- | --- |
| A · Capture and browse | ![Journal — native screen](images/view-ui-ux/screens/journal.png) | ![Dream Editor — native screen](images/view-ui-ux/screens/capture-edit.png) | + opens a new dream; a saved dream opens Dream detail, then Edit text opens the editor. Done returns to the caller; failed saves retain a draft. |
| B · Reflect and discuss | ![Dream Detail — native screen](images/view-ui-ux/screens/detail.png) | ![Discussion — native screen](images/view-ui-ux/screens/conv.png) | Conversation opens discussion for this dream. Back returns to detail. Message actions open the shared editors. |
| B · Inspect context | ![Information used — native screen](images/view-ui-ux/screens/sources.png) | ![Note — native screen](images/view-ui-ux/screens/note.png) | A used-source link opens its record and returns to the source context. The current sheet shows sources already used; selecting inputs for a future analysis is planned (§5.3). |
| C · Correct patterns | ![Pattern list — native screen](images/view-ui-ux/screens/patterns.png) | ![Pattern detail — native screen](images/view-ui-ux/screens/pattern-controls.png) | Select a pattern, inspect evidence, rename/dismiss/split, then return to the list. A supporting dream opens Dream detail. |
| D · Keep life context | ![Life notes — native screen](images/view-ui-ux/screens/notes.png) | ![Note editor — native screen](images/view-ui-ux/screens/editor.png) | Add note or Edit opens the shared fields. Save returns to the caller; closing unsaved edits resolves save/discard/continue. |
| E · Privacy and deletion | ![Settings — native screen](images/view-ui-ux/screens/settings.png) | ![Delete journal — native screen](images/view-ui-ux/screens/delete.png) | Settings exposes context permission and deletion. Cancel preserves the journal; successful deletion returns to first launch. |

[Download the current native screen map](files/DreamLog_Flow_Map.html) and open it locally to inspect connected screens and their behavior.

### 1.3 Current interaction behavior

| Area | What the native app does |
| --- | --- |
| Dream editing | Uses a shared editor for new and existing dreams. Title editing is in the header. Done and Back attempt saving; failed saves preserve a draft. |
| Dream detail | Separates writing from summary and analysis; sections can fold and be arranged. AI use stays last; Delete Dream is near the date. |
| Analysis context | Information used shows actual sources selected by the backend. Source links open their records. Update Analysis regenerates the analysis and resets discussion context with confirmation when appropriate. |
| Discussion | Streams replies. Start afresh keeps earlier messages visible while beginning a new context. User-message actions open a dream or Life note editor for review and saving. |
| Patterns | Exposes supporting dreams, Rename, per-dream Dismiss, and Split. These operations change grouping rather than dream text. |
| Life notes | Offers search, filters, Add note, read/edit modes, photos, and item permission. Closing unsaved changes offers Save and close, Discard, or Keep editing. |
| Privacy | Combines global history access in Settings with item-level controls. A changed notice requires renewed acknowledgment; journal deletion confirms scope and offers retry on failure. |

## 2. Summary of Findings

### 2.1 Study setup and overall results

Five iPhone users participated. None had used a dedicated dream app; phone-journaling experience ranged from never to daily, dream recall ranged from low to very frequent, and voice input was rarely used. Participants used a clickable HTML prototype with a demo user already signed in. Each session included a pre-test, 26 think-aloud tasks, and a post-test SUS questionnaire and debrief. The moderator did not tell participants that an action was “correct.” Measures included task success, taps, time, and SUS.

Summary of Findings reports a **mean SUS of 88.5**, above its stated benchmark of 68, and **99 taps per session against a design optimum of 69**, approximately 44% more. All five participants found the bottom tabs easy to distinguish. Users appreciated capture autosave once they noticed it and praised the clean garden/journal presentation. Core capture, journal, chat, pattern, and image flows could be completed without route hints.

The main weakness was discovering the right control within a destination. Small icons, hidden menus, ambiguous labels, and a long dream-detail page increased effort even when users ultimately completed a task. High overall satisfaction therefore coexisted with substantial friction in editing, context selection, and privacy controls.

### 2.2 Findings by interaction

| Finding | Observed evidence | Design implication |
| --- | --- | --- |
| F1 · Title editing was hard to discover | T03: 80% reported success; 4.2 taps against 2 expected. Users missed rename and edited the dream body instead. | Put title and body behind one labeled Edit action. |
| F2 · Search was bypassed | T04: four of five participants scrolled to “moon” rather than using the search box. | Keep search visible with the list; finding an item does not necessarily demonstrate use of search. |
| F3 · Annotate and Notes overlapped in users' understanding | T09: users looked in Notes first; 6.4 taps against 2 expected and approximately 66 seconds against a target of at most 40 seconds. | Remove the competing Annotate destination and make Life notes the clear destination for personal context. |
| F4 · Bringing context into chat was difficult | T11: 7.2 taps against 4 expected; one participant used 22 taps. The composer + was not discoverable. | Use explicit actions on the message whose content the user wants to retain. |
| F5 · “Save a fact” was unclear | T12 was completable, but participants questioned the word “fact.” | Name the destination and allow review before saving. |
| F6 · Image generation, keeping, and preview choice were not clearly connected | T13: 70% reported success and 3.4 taps against 2 expected. Users forgot Save to list; T14 took as many as 7 taps for one participant. | Present the complete image lifecycle in one workspace with state-specific actions. |
| F7 · Choosing life context for analysis was the largest navigation problem | T23: 40% reported success and 12.2 taps against 6 expected. The control under More was confused with Conversation. | Put Supporting life notes beside Analysis and separate source inspection from discussion. |
| F8 · AI permissions were difficult to locate and understand | T24/T25: 40%/62% reported success. Participants confused Settings with per-item Allow AI use and asked where AI controls were. | Expose item permissions on the record; explain their relationship to global context permission. |
| F9 · Dream detail overloaded users | Multiple analysis entry points and long content hid important actions. | Fold sections under headings and allow arrangement while keeping AI use in a predictable position. |
| F10 · Corrections and cross-tab work were effortful | Debriefs named pattern split, rename, AI exclusion, and cross-tab tasks as difficult. T17 used 4 taps against 2 expected; T21 used 6 against 3. | Put corrections on the pattern page and make note creation/editing consistent with dream editing. |

### 2.3 Complete task results

The following task results are from Summary of Findings and describe the tested prototype before the redesign.

| Task | Expected taps | Average taps | Reported success |
| --- | ---: | ---: | ---: |
| T01 · Capture a dream by typing | 2 | 3.0 | 100% |
| T02 · Capture a dream by voice | 3 | 3.6 | 100% |
| T03 · Rename a dream | 2 | 4.2 | 80% |
| T04 · Search the journal | 2 | 1.2 | 90% |
| T05 · Filter the journal | 3 | 3.8 | 90% |
| T06 · Reopen a saved dream | 1 | 1.0 | 100% |
| T07 · Add a tag | 2 | 2.8 | 90% |
| T08 · Edit a dream | 2 | 3.2 | 100% |
| T09 · Add your own interpretation | 2 | 6.4 | 90% |
| T10 · Start a conversation | 2 | 4.6 | 100% |
| T11 · Bring a life note into the conversation | 4 | 7.2 | 80% |
| T12 · Save a fact from a conversation | 2 | 2.4 | 100% |
| T13 · Generate and keep an image | 2 | 3.4 | 70% |
| T14 · Set a dream preview | 1 | 3.0 | 100% |
| T15 · Delete an image version | 2 | 2.4 | 100% |
| T16 · Rename a pattern | 4 | 4.8 | 100% |
| T17 · Split a pattern | 2 | 4.0 | 100% |
| T18 · Dismiss a pattern | 3 | 3.0 | 100% |
| T19 · Add a pattern | 3 | 3.4 | 100% |
| T20 · Edit a pattern's supporting dreams | 3 | 3.8 | 100% |
| T21 · Add a life note | 3 | 6.0 | 100% |
| T22 · Delete a dream | 4 | 3.8 | 100% |
| T23 · Get analysis using a chosen life note | 6 | 12.2 | 40% |
| T24 · Exclude a dream from AI use | 3 | 4.6 | 40% |
| T25 · Exclude a life note from AI use | 4 | 4.0 | 62% |
| T26 · Control life-note use | 2 | 2.0 | 90% |

T04's low tap count accompanies search bypass, so it is not evidence that the search control itself was efficient. Likewise, successful pattern tasks still generated negative debrief feedback and extra taps. Completion and ease of use are evaluated separately.

## 3. Changes to UIUX Design

This section covers the ten changes documented in Changes to UIUX Design. The target interaction column records each design decision; the status column distinguishes implemented behavior from remaining work in section 5. Video references refer to the [best-of usability recording](https://youtu.be/X8HdKwAPjeQ).

| Change | Tested problem / previous interaction | Target interaction | Design justification and evidence | Status in documented native app |
| --- | --- | --- | --- | --- |
| C1 · Unified editing | Small title pencil and separate body editing; inconsistent note editing. | One labeled Edit action opens title and body in the same sheet. Cancel and Save appear together at the bottom for dreams and notes. | E-DA §§2–3: reuse create/edit forms and explicit commit/cancel. F1; T03 4.2/2 taps, 80%. Video 0:00–0:36. | Planned refinement: title editing exists; the unified labeled action and bottom Save/Cancel remain to be completed. |
| C2 · Remove Annotate | Users searched Notes for personal interpretation. | Remove Annotate. Keep Life notes as its own tab with Add note on the list. | E-DA §§2, 6: Life Notes is the reusable destination for dated personal context. F3; T09 6.4/2 taps. Video 1:05–2:03. | Implemented: separate Life notes tab and Add note. |
| C3 · Explicit chat message actions | Composer + was difficult to find; “fact” did not communicate what would be saved. | User messages offer Remember in profile and Add to dream; remove the composer +. Each action opens the corresponding editor before saving. | E-DA §§3, 5: preserve authorship and review copied text in an existing form. F4–F5; T11 7.2/4 taps, one participant 22. Video 2:04–3:01. | Implemented: explicit message-to-editor handoffs; this changes the old attachment workflow. |
| C4 · Fold and arrange detail sections | Long content hid analysis and permission actions. | Each section folds under its heading. Arrange sections changes the content order; AI use stays last among the content sections. | E-DA §§2, 4: prioritize original writing and analysis on one readable page. F9; T11/T24. Video 2:04–3:01 and 3:50–4:46. | Implemented: folding and section arrangement. |
| C5 · Unified image workspace | Separate top-level Generate/Edit actions fragmented generation and keeping. | One flow: edit scene/style → Generate → review → Keep → select a version → set preview or delete. | E-DA §5 already places the image lifecycle in one workspace; the redesign restores that continuity. F6; T13 3.4/2 taps, 70%. Video 3:02–3:17. | Planned: image generation, kept versions, and preview selection. |
| C6 · Context beside Analysis | Chosen-note analysis was hidden under More and confused with Conversation. | Supporting life notes (n) › sits beside Analysis and opens a sheet to add or undo note selections for the next analysis. | E-DA §§4, 7: expose context and distinguish candidate inputs from sources used. F7; T23 12.2/6 taps, 40%. Video 3:20–3:49. | Partial: source inspection exists; add/undo selection is planned. |
| C7 · Visible AI-use controls | More hid exclusions; global and item permissions were confused. | Remove More. Keep AI use visible as the final content section, followed by Delete Dream in the target layout. | E-DA §§3, 7: item control is explicit, exclusion overrides category access, and deletion is separate. F8; T24/T25 40%/62%. Video 3:50–4:46. | Partial: visible AI use exists; Delete Dream remains near the date rather than after AI use. |
| C8 · Search Life notes | Scrolling long note lists made relevant context difficult to find. | Add search like Journal, with meaning-ranked results. Preserve query and list context when opening a result. | E-DA §2: controls belong with the results they affect; §6: Life Notes is a browsable context collection. Qualitative user feedback documented in Changes to UIUX Design. | Implemented: Life notes search, including semantic search. |
| C9 · Corrections beside pattern evidence | Split and dismiss were difficult to locate. | Put Split and Dismiss on the pattern page alongside supporting dreams; keep Rename there as well. | E-DA §6: inspect and correct grouping without a chain of small screens. F10; T17 4/2 taps and debrief feedback. | Implemented: corrections beside evidence, with per-dream dismissal. |
| C10 · Consistent note Edit sheet | Editing an existing note in place felt unlike editing a dream. | Open note Edit as a sheet from below, using the same placement of Save/Cancel as dream editing. | E-DA §§2–3: shared editing conventions reduce relearning. F10 and qualitative feedback documented in Changes to UIUX Design. | Planned refinement: read/edit modes exist; the uniform bottom sheet remains to be completed. |

C3 changes the workflow: it saves message content into a dream or life note rather than attaching an existing life note to a chat turn. It therefore addresses the discoverability of retaining content, while manual chat attachment remains a separate capability. C6 likewise distinguishes inspecting sources already used from selecting notes for a new analysis; the two states must have different labels.

## 4. Design Evolution from E-DB

### 4.1 Design basis and rationale

The original design and subsequent revisions draw on three sources:

| Source | Contribution |
| --- | --- |
| [Exhibit E-DA — interaction specification](files/Exhibit_E-DA.txt) | Screen responsibilities, design rationale, record editing, source inspection, permissions, and recovery rules. Section references below refer to this exhibit. |
| [Exhibit E-DB — original eight-page screen exhibit](files/04_Exhibit_E-DB.pdf), with [screen descriptions](files/Exhibit_E-DB.txt) | Pages 1–8 correspond to S01 Journal, S02 Dream Editor, S03 Dream Detail, S04 Conversation, S05 Visuals, S06 Patterns, S07 Life Notes, and S08 Preferences. These identifiers remain the design's screen-family references. |
| [DreamLog Final UIUX](https://docs.google.com/presentation/d/1RLcQTLIG8DcYC0CCPx4fzDN3INxJGl8yOjgIWnNuqoU/edit) | Final UIUX workflows, Summary of Findings, and Changes to UIUX Design. |

E-DA/E-DB describe the original eight-screen static prototype. The results below concern the later clickable HTML prototype and its T01–T26 study. Final UIUX documents the native workflows; Changes to UIUX Design specifies the redesign decisions. Section 1 shows the documented native implementation; section 5 specifies the remaining design work.

The design retains five principles from E-DA:

1. **Capture first.** Saving writing does not wait for analysis or transcription (§4).
2. **Keep controls beside their content.** Search stays with its list; sources stay with analysis; pattern corrections stay with supporting dreams (§§2, 4, 6).
3. **Reuse familiar editors.** Creating and editing a record share fields, and saving returns to the originating context (§§2–3).
4. **Preserve authorship and evidence.** Original writing, interpretation, and supporting excerpts remain distinct; copying discussion text opens an editor for review (§§3–5).
5. **Make permission and destructive actions explicit.** Item exclusions override category access; disabling AI does not delete writing; deletion requires confirmation (§§3, 7).

### 4.2 Original screen families and their successors

| E-DB family |Current counterpart / design target | Main entry and return |
| --- | --- | --- |
| S01 Journal | Home and Journal | Home latest dream opens S03; Journal search/filter results open S03; Back preserves the originating list. |
| S02 Dream Editor | Add/Edit dream sheet | Home Type a dream, center +, S03 Edit, or S04 Add to dream; save/cancel returns to the caller. |
| S03 Dream Detail | Dream detail, Analysis, used sources; input selection planned | From Journal, Home, or pattern evidence; Back returns to that source. |
| S04 Conversation | Discussion | From S03; Back returns to that dream. Editor handoffs return to discussion. |
| S05 Visuals | Planned image workspace | Target: enter from Dream detail and return to the same dream. |
| S06 Patterns | Pattern list, Garden, pattern detail | Pattern tab or Home Garden; a supporting dream opens S03 and returns to the same pattern. |
| S07 Life Notes | List, read view, Add/Edit sheet | Life notes tab, analysis source link, or S04 Remember in profile; return follows the entry context. |
| S08 Preferences | First-launch Privacy, Settings, Profile | Privacy acknowledgment opens Home; Settings returns through normal navigation; whole-journal deletion returns to first launch. |

### 4.3 Updated UIUX flow map using E-DB screens

These maps use the eight individual screen pages from [the original E-DB PDF](files/04_Exhibit_E-DB.pdf). Screen artwork is preserved; the arrows and C1–C10 annotations specify the updated routes and redesign decisions. The original on-screen labels remain visible as the design baseline. Section 5 defines the pending refinements. These are design-evolution maps, not screenshots of the current app.

[Download the zoomable E-DB flow map](files/EDB_Flow_Map_2.html) and open it locally. The four maps below are also readable directly in this document. Green arrows identify forward actions; orange arrows identify return or destination-switch actions.

**A · Capture, reopen, and edit — S01 / S03 / S02**

![Updated record and editing flow using E-DB screens](images/view-ui-ux/edb/flow-a.png)

Journal opens a saved dream; Edit opens the shared dream editor. Save or Cancel returns to that dream. New capture from Home or + returns to its caller instead. C1 unifies title/body editing; C4/C7 reorganize detail and permission controls. Supporting findings: T03, T11, T24–T25.

**B · Reflect, discuss, and retain context — S03 / S04 / S07**

![Updated discussion and context flow using E-DB screens](images/view-ui-ux/edb/flow-b.png)

Discussion opens from a dream. Remember in profile opens the shared Life note editor; saving or canceling returns to discussion. Add to dream uses S02. The Supporting life notes entry beside Analysis separately opens source inspection and next-analysis selection. C2/C3/C6/C10 address T09, T11–T12, T21, and T23.

**C · Inspect patterns and manage visuals — S06 / S03 / S05**

![Updated pattern evidence and image flow using E-DB screens](images/view-ui-ux/edb/flow-c.png)

A supporting dream opens from its pattern and returns to that pattern. Visuals opens from the dream and keeps generation, keeping, and version management in one workspace. Selecting a preview updates S01; Back returns to S03. C5/C9 respond to T13–T17 and pattern-correction debriefs.

**D · Permissions and life context — S08 / S01 / S07**

![Updated permissions and life context flow using E-DB screens](images/view-ui-ux/edb/flow-d.png)

S08 supplies the original preferences screen family. The final entry is Privacy notice → Acknowledge → Home; Settings is a bottom destination. Item exclusions remain on dreams and notes, while global history permission lives in Settings. Life notes uses its own tab, search, and shared Add/Edit sheet. C7/C8/C10 address T21 and T24–T26.

**Individual original screens**

| E-DB page | Original screen | Corresponding updated map |
| --- | --- | --- |
| 1 | [S01 Journal](images/view-ui-ux/edb/S01.png) | A, D |
| 2 | [S02 Dream Editor](images/view-ui-ux/edb/S02.png) | A |
| 3 | [S03 Dream Detail](images/view-ui-ux/edb/S03.png) | A, B, C |
| 4 | [S04 Conversation](images/view-ui-ux/edb/S04.png) | B |
| 5 | [S05 Visuals](images/view-ui-ux/edb/S05.png) | C |
| 6 | [S06 Patterns](images/view-ui-ux/edb/S06.png) | C |
| 7 | [S07 Life Notes](images/view-ui-ux/edb/S07.png) | B, D |
| 8 | [S08 Preferences](images/view-ui-ux/edb/S08.png) | D |

## 5. Planned Design Changes

These changes extend the native baseline shown in section 1. They are target behavior for implementation, not current app capabilities.

### 5.1 Remaining work at a glance

| Area | Documented native behavior |Remaining design work |
| --- | --- | --- |
| Capture and editing | Shared dream editor, title editing, drafts and save recovery | Unified labeled Edit and consistent bottom Save/Cancel across dreams and notes (C1/C10); voice capture extension |
| Detail organization | Folding, Arrange sections, AI use last | Target Delete Dream placement after AI use; baseline has deletion near the date |
| Discussion | Add to dream and Remember in profile open editors | Tone/perspective extension; manual attachment is not supplied by these actions |
| Analysis context | Information used exposes actual sources | Add/undo selection and explicit next-analysis input state (C6) |
| Life notes | Dedicated tab, Add, search, read/edit, photos and unsaved-change handling | Uniform Edit sheet presentation (C10) |
| Patterns | Supporting dreams, rename, per-dream dismiss, split | Keep whole-pattern hide/restore distinct if added; manual pattern creation is not in the native flow |
| Images | No native image workspace in this baseline | Implement S05 and its journal preview integration (C5) |
| Privacy | Notice, Settings, global history and item controls, journal deletion | Verify discoverability after the target detail-layout changes |

### 5.2 Consistent dream and note editing — C1/C10

Use one labeled Edit action to open title and body in the same sheet. Keep Save and Cancel together at the bottom for both record types. Creating and editing share fields; editing updates the same record. Preserve the caller so a successful save returns to the originating dream, note list, or discussion.

Cancel closes an unchanged editor. With unsaved edits, offer Save and close, Discard, or Keep editing. Failed saves retain entered text and photos and allow retry; prevent duplicate submissions. Preserve recoverable dream drafts unless the user explicitly discards them.

This extends the existing editors using E-DA §§2–3's shared-form rationale and addresses F1/F10, particularly T03 and T21.

### 5.3 Select life notes for the next analysis — C6

Place Supporting life notes (n) › beside Analysis. Separate **Used in this analysis**, which shows the recorded source set, from **For next analysis**, which allows eligible notes to be added or selection changes undone. Opening a source record does not select it. Closing without applying leaves the selection unchanged.

Applying a changed selection exposes Generate based on new life notes. Only deliberate regeneration uses that selection; update the used-source list after success. A failure preserves the old analysis and pending choice for retry. If regeneration resets discussion context, confirm that consequence before proceeding.

Excluded or globally disallowed notes cannot be selected. Show the reason instead of enabling permission silently. Edits to source records or permissions mark affected analysis context stale. This extends the current source inspector using E-DA §§4/7's distinction between inputs and evidence and addresses T23's 12.2 taps against 6 expected and 40% reported success.

### 5.4 Generate, keep, and manage images — C5

Dream detail opens a single image workspace containing editable scene description, style, result, and kept versions. Generate shows progress and then an unkept result; failure retains the prompt for retry. Regenerate replaces only the unkept result. Keep saves a distinct version with its prompt and style.

Selecting a kept version exposes Set Journal Preview and Delete Image. The active preview is visibly selected. Deletion confirms the chosen version and preserves other images and dream text. Deleting the active preview falls back to another kept image or the default icon. Back returns to the same dream.

```mermaid
flowchart TD
  D["S03 Dream Detail"] -->|Open Visuals| P["S05 Scene and style"]
  P -->|Generate| U["Unkept result"]
  U -->|Regenerate| P
  U -->|Keep| K["Kept versions"]
  K -->|Select version| A["Preview or delete"]
  A -->|Set preview| J["S01 Journal cover updated"]
  A -->|Confirm delete| K
  P -->|Back| D
  K -->|Back| D
```

Generation and keeping are separate transitions. Returning to the dream preserves kept versions. Selecting a preview changes the journal card without changing the dream text.

This follows E-DA §5's image lifecycle and addresses T13–T15. The original S05 screen is shown in section 4; it is not a native implementation screenshot.

### 5.5 Detail layout and privacy controls — C7

Keep the implemented folding, arrangement, and AI-use section. Move Delete Dream from its current location near the date to after AI use in the target layout. Keep deletion visually separate from permission changes and retain its confirmation.

Global context permission remains in Settings; item-level exclusion remains on the dream or note. Exclusion overrides global access without deleting saved writing. This applies E-DA §§3/7 and responds to the discovery problems in T24–T26.

### 5.6 Other extensions from E-DA

**Voice capture:** keep Record → Stop → review/edit transcript → Insert inside the dream editor. Discard removes the unaccepted recording/transcript; denied microphone access leaves typing available. Transcription must not replace typed text silently or block saving available writing (E-DA §4).

**Discussion perspectives:** add visible tone and perspective choices to the existing discussion flow, with labeled replies and per-role progress/failure states (E-DA §5). The current message actions continue to open editors for review; they do not attach an existing note to a chat turn.

**Pattern operations:** the current Dismiss removes a supporting dream from a grouping. If whole-pattern Hide/Restore from E-DA §6 is added, label it separately. Manual pattern creation is not supplied by the global + action.

### 5.7 Acceptance checks for the revised design

| Scenario | Expected outcome | Basis |
| --- | --- | --- |
| Edit a dream title | One labeled Edit opens title and body; Save changes the same record; Cancel preserves committed content. | C1; T03 |
| Close a changed note | Save and close, Discard, and Keep editing each produce the named result; no silent save or loss. | C10; T21 |
| Keep discussion content | Each message action opens the correct editor; cancel saves nothing; successful save returns to discussion. | C3; T11/T12 |
| Change analysis inputs | Inspecting sources does not select them; applying a selection does not regenerate until requested; failure keeps prior analysis. | C6; T23 |
| Exclude a record | Item AI use is reachable without More; exclusion overrides global access; saved writing stays readable. | C7; T24/T25 |
| Generate and keep an image | Generate creates an unkept result; Keep creates a version; setting/deleting the preview updates the journal correctly. | C5; T13–T15 |
| Correct a pattern | Rename, dismiss, and split change only the intended grouping; evidence navigation returns to the same pattern. | C9; T16–T20 |
| Save with a failure | Entered content remains available, retry is possible, and duplicate records are not created. | E-DA §§3–4 |
| Delete a journal | Cancel preserves data; failure remains recoverable; success returns to first launch. | Final UIUX · Privacy and deletion |

Repeat the affected tasks after implementing the revisions, recording success, taps, time, and participant explanations. The study's expected tap counts are comparison targets, not measured outcomes of the revised design.

## References

- [Final UIUX — workflows, Summary of Findings, and Changes to UIUX Design](https://docs.google.com/presentation/d/1RLcQTLIG8DcYC0CCPx4fzDN3INxJGl8yOjgIWnNuqoU/edit).
- [Usability study and recordings](https://docs.google.com/presentation/d/1Sjds1BjjE0WT7DeOq2dktJTmPLIn8yRie0irBqiEUpk/edit).
- [Best-of usability video](https://youtu.be/X8HdKwAPjeQ) and [final UIUX demo](https://youtu.be/crWkqnh4e4w).
- [E-DA source](files/Exhibit_E-DA.txt), [E-DB original screen PDF](files/04_Exhibit_E-DB.pdf), and [E-DB screen descriptions](files/Exhibit_E-DB.txt).
- [Project instructions and peer-review pledge](https://github.com/ShuttleCode-DreamLog/ShuttleCode/wiki/AGENTS.md,-Honor-Code,-and-Peer-Review-Pledge).
