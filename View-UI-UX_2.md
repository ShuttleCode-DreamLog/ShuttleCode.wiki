# View UI/UX — DreamLog

DreamLog helps people capture dreams before they fade, revisit their writing, and explore connections with earlier dreams and everyday life. This document brings the original interaction design, usability findings, and final redesign together into an implementation specification.

## 1. Design basis

The design draws on three sources:

| Source | Contribution |
| --- | --- |
| [Exhibit E-DA — interaction specification](files/Exhibit_E-DA.txt) | Screen responsibilities, design rationale, record editing, source inspection, permissions, and recovery rules. Section references below refer to this exhibit. |
| [Exhibit E-DB — original eight-page screen exhibit](files/04_Exhibit_E-DB.pdf), with [screen descriptions](files/Exhibit_E-DB.txt) | Pages 1–8 correspond to S01 Journal, S02 Dream Editor, S03 Dream Detail, S04 Conversation, S05 Visuals, S06 Patterns, S07 Life Notes, and S08 Preferences. These identifiers remain the design's screen-family references. |
| [DreamLog Final UIUX](https://docs.google.com/presentation/d/1RLcQTLIG8DcYC0CCPx4fzDN3INxJGl8yOjgIWnNuqoU/edit) | Final UIUX workflows, Summary of Findings, and Changes to UIUX Design. |

E-DA/E-DB describe the original eight-screen static prototype. The results below concern the later clickable HTML prototype and its T01–T26 study. Final UIUX documents the native workflows; Changes to UIUX Design specifies the redesign decisions. Sections 3–5 specify the target interactions; section 6 identifies the remaining differences from the documented native implementation.

The design retains five principles from E-DA:

1. **Capture first.** Saving writing does not wait for analysis or transcription (§4).
2. **Keep controls beside their content.** Search stays with its list; sources stay with analysis; pattern corrections stay with supporting dreams (§§2, 4, 6).
3. **Reuse familiar editors.** Creating and editing a record share fields, and saving returns to the originating context (§§2–3).
4. **Preserve authorship and evidence.** Original writing, interpretation, and supporting excerpts remain distinct; copying discussion text opens an editor for review (§§3–5).
5. **Make permission and destructive actions explicit.** Item exclusions override category access; disabling AI does not delete writing; deletion requires confirmation (§§3, 7).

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

This section covers the ten changes documented in Changes to UIUX Design. The “final interaction” column defines the design target; implementation status appears in section 6. Video references refer to the [best-of usability recording](https://youtu.be/X8HdKwAPjeQ).

| Change | Tested problem / previous interaction | Final interaction | Design justification and evidence |
| --- | --- | --- | --- |
| C1 · Unified editing | Small title pencil and separate body editing; inconsistent note editing. | One labeled Edit action opens title and body in the same sheet. Cancel and Save appear together at the bottom for dreams and notes. | E-DA §§2–3: reuse create/edit forms and explicit commit/cancel. F1; T03 4.2/2 taps, 80%. Video 0:00–0:36. |
| C2 · Remove Annotate | Users searched Notes for personal interpretation. | Remove Annotate. Keep Life notes as its own tab with Add note on the list. | E-DA §§2, 6: Life Notes is the reusable destination for dated personal context. F3; T09 6.4/2 taps. Video 1:05–2:03. |
| C3 · Explicit chat message actions | Composer + was difficult to find; “fact” did not communicate what would be saved. | User messages offer Remember in profile and Add to dream; remove the composer +. Each action opens the corresponding editor before saving. | E-DA §§3, 5: preserve authorship and review copied text in an existing form. F4–F5; T11 7.2/4 taps, one participant 22. Video 2:04–3:01. |
| C4 · Fold and arrange detail sections | Long content hid analysis and permission actions. | Each section folds under its heading. Arrange sections changes the content order; AI use stays last among the content sections. | E-DA §§2, 4: prioritize original writing and analysis on one readable page. F9; T11/T24. Video 2:04–3:01 and 3:50–4:46. |
| C5 · Unified image workspace | Separate top-level Generate/Edit actions fragmented generation and keeping. | One flow: edit scene/style → Generate → review → Keep → select a version → set preview or delete. | E-DA §5 already places the image lifecycle in one workspace; the redesign restores that continuity. F6; T13 3.4/2 taps, 70%. Video 3:02–3:17. |
| C6 · Context beside Analysis | Chosen-note analysis was hidden under More and confused with Conversation. | Supporting life notes (n) › sits beside Analysis and opens a sheet to add or undo note selections for the next analysis. | E-DA §§4, 7: expose context and distinguish candidate inputs from sources used. F7; T23 12.2/6 taps, 40%. Video 3:20–3:49. |
| C7 · Visible AI-use controls | More hid exclusions; global and item permissions were confused. | Remove More. Keep AI use visible as the final content section, followed by Delete Dream in the target layout. | E-DA §§3, 7: item control is explicit, exclusion overrides category access, and deletion is separate. F8; T24/T25 40%/62%. Video 3:50–4:46. |
| C8 · Search Life notes | Scrolling long note lists made relevant context difficult to find. | Add search like Journal, with meaning-ranked results. Preserve query and list context when opening a result. | E-DA §2: controls belong with the results they affect; §6: Life Notes is a browsable context collection. Qualitative user feedback documented in Changes to UIUX Design. |
| C9 · Corrections beside pattern evidence | Split and dismiss were difficult to locate. | Put Split and Dismiss on the pattern page alongside supporting dreams; keep Rename there as well. | E-DA §6: inspect and correct grouping without a chain of small screens. F10; T17 4/2 taps and debrief feedback. |
| C10 · Consistent note Edit sheet | Editing an existing note in place felt unlike editing a dream. | Open note Edit as a sheet from below, using the same placement of Save/Cancel as dream editing. | E-DA §§2–3: shared editing conventions reduce relearning. F10 and qualitative feedback documented in Changes to UIUX Design. |

C3 changes the workflow: it saves message content into a dream or life note rather than attaching an existing life note to a chat turn. It therefore addresses the discoverability of retaining content, while manual chat attachment remains a separate capability. C6 likewise distinguishes inspecting sources already used from selecting notes for a new analysis; the two states must have different labels.

## 4. Updated UIUX Flow Map

### 4.1 Destinations and screen families

The final navigation adds Home and a Settings tab to the original E-DB organization. Journal, Pattern, Life notes, and Settings are the four bottom destinations. The center + always opens a new dream editor, including when pressed from Pattern or Life notes. Add note remains a labeled action inside Life notes.

| E-DB family | Final destination / workspace | Main entry and return |
| --- | --- | --- |
| S01 Journal | Home and Journal | Home latest dream opens S03; Journal search/filter results open S03; Back preserves the originating list. |
| S02 Dream Editor | Add/Edit dream sheet | Home Type a dream, center +, S03 Edit, or S04 Add to dream; save/cancel returns to the caller. |
| S03 Dream Detail | Dream, Analysis, context sheet | From Journal, Home, or pattern evidence; Back returns to that source. |
| S04 Conversation | Discussion | From S03; Back returns to that dream. Editor handoffs return to discussion. |
| S05 Visuals | Scene, result, kept versions | From S03; Back returns to the same dream. |
| S06 Patterns | Pattern list, Garden, pattern detail | Pattern tab or Home Garden; a supporting dream opens S03 and returns to the same pattern. |
| S07 Life Notes | List, read view, Add/Edit sheet | Life notes tab, analysis source link, or S04 Remember in profile; return follows the entry context. |
| S08 Preferences | First-launch Privacy, Settings, Profile | Privacy acknowledgment opens Home; Settings returns through normal navigation; whole-journal deletion returns to first launch. |

### 4.2 Navigation map

```mermaid
flowchart TD
  P["Privacy notice"] -->|Acknowledge| H["Home"]
  H -->|Type a dream or +| E["S02 Dream Editor"]
  H -->|Latest dream| D["S03 Dream Detail"]
  J["S01 Journal"] -->|Open dream| D
  J -->|Add dream| E
  D -->|Edit| E
  E -->|Save or cancel| R["Return to caller"]
  D -->|Conversation| C["S04 Discussion"]
  D -->|Visuals| V["S05 Image workspace"]
  C -->|Add to dream| E
  C -->|Remember in profile| N["S07 Note editor"]
  L["S07 Life notes"] -->|Add or edit| N
  N -->|Save or cancel| R
  H -->|Garden| T["S06 Patterns"]
  T -->|Supporting dream| D
  D -->|Supporting note| L
  S["S08 Settings"] -->|Delete journal confirmed| P
```

The four tabs switch destinations directly; they are not steps in a required sequence. Back restores the previous context. Section 5 specifies action outcomes and recovery paths.

### 4.3 Updated flows using the original E-DB screens

These maps use the eight individual screen pages from [the original E-DB PDF](files/04_Exhibit_E-DB.pdf). Screen artwork is preserved; the arrows and C1–C10 annotations specify the updated routes and redesign decisions. The original on-screen labels remain visible as the design baseline. Section 5 defines the revised controls and behavior.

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

### 4.4 Native implementation reference

The following individual screenshots show the native implementation used in the final walkthrough. Their S01–S08 labels map them to E-DB screen families; they are current-app screenshots. The [interactive native screen map](files/DreamLog_Flow_Map.html) provides the larger connected view and screenshot inspection.

| Flow | Entry screen | Next screen | Transition and return |
| --- | --- | --- | --- |
| A · Capture and browse | ![S01 Journal — native screen](images/view-ui-ux/screens/journal.png) | ![S02 Dream Editor — native screen](images/view-ui-ux/screens/capture-edit.png) | + opens a new dream; a saved dream opens S03 then Edit opens S02. Done returns to the caller; failed saves retain a draft. |
| B · Reflect and discuss | ![S03 Dream Detail — native screen](images/view-ui-ux/screens/detail.png) | ![S04 Discussion — native screen](images/view-ui-ux/screens/conv.png) | Conversation opens discussion for this dream. Back returns to detail. Message actions open the shared editors. |
| B · Inspect context | ![S03 Information used — native screen](images/view-ui-ux/screens/sources.png) | ![S07 Note — native screen](images/view-ui-ux/screens/note.png) | A used-source link opens its record and returns to the source context. The target add/undo chooser is specified in §5.3. |
| C · Correct patterns | ![S06 Pattern list — native screen](images/view-ui-ux/screens/patterns.png) | ![S06 Pattern detail — native screen](images/view-ui-ux/screens/pattern-controls.png) | Select a pattern, inspect evidence, rename/dismiss/split, then return to the list. A supporting dream opens S03. |
| D · Keep life context | ![S07 Life notes — native screen](images/view-ui-ux/screens/notes.png) | ![S07 Note editor — native screen](images/view-ui-ux/screens/editor.png) | Add note or Edit opens the shared fields. Save returns to the caller; closing unsaved edits resolves save/discard/continue. |
| E · Privacy and deletion | ![S08 Settings — native screen](images/view-ui-ux/screens/settings.png) | ![S08 Delete journal — native screen](images/view-ui-ux/screens/delete.png) | Settings exposes context permission and deletion. Cancel preserves the journal; successful deletion returns to first launch. |

### 4.5 Visuals flow — S05 design target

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

## 5. UIUX Design Implementation

The following contracts specify the intended behavior after redesign. They translate the design decisions into screen behavior, action outcomes, and recovery rules.

### 5.1 Shared navigation and editing

- Keep the caller when opening an editor: Journal, dream detail, Life notes, or discussion. Successful save returns to that caller and refreshes the changed record.
- Use one labeled Edit action for a saved dream or note. Present title and body together, with optional metadata below and Save/Cancel together at the bottom.
- Create and Edit share fields. Save updates the existing record when editing; it must not create a duplicate. Nonblank text is required for a dream; a life note can contain text or a photo.
- Cancel with no changes closes the sheet. With changes, offer Save and close, Discard, or Keep editing. Discard leaves the committed record unchanged. Unsaved dream capture remains recoverable unless the user explicitly discards the draft.
- Saving failure preserves entered content and keeps a retry path. Disable duplicate submission while saving. A processing indicator must not hide already saved writing.
- Keep readable labels, native text sizing, sufficient touch areas, and textual state labels alongside color. Use one scrollable content area rather than nested horizontal controls.

These rules extend E-DA §§2–3 and §8 and implement C1/C10 in response to F1/F10.

### 5.2 Record and browse — S01/S02

Journal shows date, title, preview or default icon, and a text excerpt. Search and date/mood/tag filters update the same list. Opening a result and returning preserves query, filters, and position. No matches keeps these controls available and offers clearing them. Meaning-search failure retains the query and permits text matching.

Home Type a dream and center + open a new dream. The editor prioritizes dream text, then title/date/mood/tags. Existing dreams open with committed values. Saving preserves writing immediately; analysis appears separately when ready. A failed server save retains the draft for retry.

The voice extension stays inside S02: Record → Stop → review/edit transcript → Insert. Discard removes the unaccepted recording/transcript; permission denial leaves typing available. Transcription must not silently replace typed text or block saving available writing. This retains E-DA §4's fast-capture rationale; T01/T02 support retaining accessible capture while F1 motivates the unified editor.

### 5.3 Read, inspect context, and update analysis — S03

The page prioritizes original writing, summary/analysis, and contextual actions. Headings fold each section. Arrange sections reorders content while leaving AI use last; Delete Dream follows it in the target layout. Remove More and the separate Annotate action. Editing writing uses S02; personal life context uses S07.

Place Supporting life notes (n) › beside Analysis. The sheet separates **Used in this analysis** from **For next analysis**. The first shows the recorded source set and links to those records. The second permits adding eligible notes and undoing selection changes. Closing without applying leaves the input selection unchanged; applying a changed selection exposes Generate based on new life notes. Generating uses that selection and updates the used-source list only after success.

Excluded or globally disallowed notes cannot be selected. Show the reason rather than silently enabling permission. Inspecting a note does not change selection. Changing selected inputs does not rewrite an existing analysis until regeneration. Failure preserves the old analysis and pending choice for retry. A successful update replaces the analysis; if it resets discussion context, confirm that consequence before proceeding.

Dream edits mark the previous analysis Outdated. Source or permission changes mark affected context stale. Show processing, failure, and completion within the analysis section, without blocking reading. This applies E-DA §§4/7's distinction between inputs and evidence and addresses F7–F9 through C4/C6/C7.

### 5.4 Discussion — S04

Open discussion from its owning dream. Send displays the user's message and an in-progress reply; failure offers retry without losing the question. Start afresh begins a new context while retaining visible earlier messages. Back returns to the same dream.

On a user message, Add to dream opens the dream editor with the proposed addition; Remember in profile opens a Life note editor with copied text. The Life note destination is made explicit in that editor. Nothing is committed until Save. Cancel returns to discussion without changing the dream or creating a note. Saving returns to discussion with confirmation of the destination.

The redesign removes the composer +. It does not silently attach notes or enable context permissions. Visible tone/perspective controls from E-DA §5 remain an extension beyond the walkthrough's single discussion flow. The shared-editor handoff retains E-DA's review-before-save principle and responds to T11/T12.

### 5.5 Generate, keep, and manage images — S05

S03 opens one workspace containing scene description, style, current result, and kept versions. The editable scene description is the image request input. Generate shows progress and then an unkept result; failure retains the prompt and permits retry. Regenerate replaces only the unkept result.

Keep saves a distinct version with its scene/style and adds a visible thumbnail. Selecting a kept version exposes Set Journal Preview and Delete Image. The chosen preview is visibly selected. Deletion names the selected version and requires confirmation; cancel preserves it. Deleting the active preview falls back to another kept image, or the default icon when none remain. Other images and dream text remain unchanged. Back returns to the same dream.

This implements C5 with E-DA §5's separate generate/keep/version states. T13/T14 show why successful generation alone must not look like a completed save or preview choice.

### 5.6 Explore and correct patterns — S06

Pattern list and Home Garden open the same pattern detail and supporting-dream evidence. Count distinct supporting dreams. A recurring pattern requires at least two eligible dreams; a resulting one-dream group is labeled Not yet recurring.

Keep Rename, Dismiss, and Split beside the evidence. Rename changes the label without editing dream text. Dismiss identifies the supporting dream being removed from the grouping. Split lets the user choose evidence for the new group, name it, and review the membership before Save; reject an empty or unchanged split. Cancel leaves membership unchanged. Opening an evidence dream and returning restores the pattern context.

The final native walkthrough uses dismissal of a supporting dream. E-DA's whole-pattern Hide/Restore is a separate operation and must not be represented by an ambiguously labeled evidence-dismiss control. The center + continues to create a dream, not a manual pattern. These decisions preserve E-DA §6's evidence-centered corrections while implementing C9 and addressing F10.

### 5.7 Add and edit life context — S07

Life notes has its own tab, visible Add note action, and search/filter controls. Meaning-ranked search stays within the note list. A note opens in read mode; Edit opens a sheet with title, text, event date, ongoing status, photos, and item permission. New notes use the same form. A blank title uses a readable fallback based on available content.

Save returns to the note list/read view or originating discussion, according to entry. Closing unsaved changes offers Save and close, Discard, or Keep editing. Failed saves preserve text and photos in the editor. Delete Note confirms the selected record and returns to the list; it does not delete the discussion from which the note originated. Source links preserve the navigation return path.

This carries E-DA §§3/6's shared note form into C2/C8/C10. Life notes is the single destination for saved life context, including content retained from discussion.

### 5.8 Privacy, permissions, and deletion — S08

First launch shows the privacy notice before Home. Acknowledge permits entry; a changed notice requires acknowledgment again. On a renewed notice, a previous user may delete the journal without accepting the new text. Ordinary requests remain gated until acknowledgment.

Settings exposes the global Use life notes and earlier dreams switch, Profile, the privacy text, and Delete my journal. Dream and note screens expose item-level AI use. An excluded item remains excluded even when global history access is on. Turning access off does not delete saved writing. Keep the global and item settings separately labeled so their different effects are visible.

Deleting one dream confirms its removal and associated content; separately saved Life notes remain. Deleting the whole journal confirms the scope, shows progress, and returns to first launch only after successful server deletion and local cleanup. Failure offers retry; cancellation preserves data when still available. Profile edits require Save profile.

The final launch gate and combined history setting supersede E-DA's Record First shortcut and separate history/notes toggles. E-DA §7's permission hierarchy remains the rationale. T24–T26 support clearer placement and explanation through C7.

## 6. Implementation Status and Verification

The native baseline documented in the existing wiki is commit `99f5e65`, reviewed November 11. Final UIUX documents those native workflows; Changes to UIUX Design specifies further refinements. The following distinction keeps the design target actionable.

| Area | Documented native behavior | Remaining design work |
| --- | --- | --- |
| Capture and editing | Shared dream editor, title editing, drafts and save recovery | Unified labeled Edit and consistent bottom Save/Cancel across dreams and notes (C1/C10); voice capture extension |
| Detail organization | Folding, Arrange sections, AI use last | Target Delete Dream placement after AI use; baseline has deletion near the date |
| Discussion | Add to dream and Remember in profile open editors | Tone/perspective extension; manual attachment is not supplied by these actions |
| Analysis context | Information used exposes actual sources | Add/undo selection and explicit next-analysis input state (C6) |
| Life notes | Dedicated tab, Add, search, read/edit, photos and unsaved-change handling | Uniform Edit sheet presentation (C10) |
| Patterns | Supporting dreams, rename, per-dream dismiss, split | Keep whole-pattern hide/restore distinct if added; manual pattern creation is not in the native flow |
| Images | Image generation/version/preview workflow specified in E-DA and the redesign | Implement S05 and its journal preview integration (C5) |
| Privacy | Notice, Settings, global history and item controls, journal deletion | Verify discoverability after the target detail-layout changes |

### Acceptance checks for the revised design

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
