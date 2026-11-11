# Exhibit E-DA — DreamLog interaction specification

## 1. Purpose and scope

DreamLog helps people capture dreams before details fade, revisit them, and reflect on connections across dreams and everyday life. The proposal's six interviews motivate fast capture, personal context, continuity, and supportive responses. Interpretations are tentative reflections, not diagnoses or established psychological facts.

The base scope follows the supplied StoryMap: 19 Skeletal and nine MVP cards. It includes dream CRUD, editable voice transcripts, search, analysis with sources, a visible multi-agent conversation, image versions, recurring patterns, and dated Life Notes. Video, weekly check-ins, sleep integration, social sharing, dream prediction, photo-library personalization, accounts, and payments are outside this prototype. External psychological-source retrieval is deferred; only dream and Life Note evidence is illustrated.

The deliverables are a written interaction contract, minimal static mobile-screen mockups, and a moderated usability script. E-DB contains exactly eight integrated static screens, S01-S08, one screen per category. During testing, the moderator presents the relevant screen and uses temporary paper annotations for input and outcomes. Records and service outcomes are fixed study fixtures.

## 2. Navigation and screen families

The three bottom tabs are **Journal**, **Patterns**, and **Life Notes**. Settings is available from every tab root. A pushed workspace has Back; editing has Save and Cancel. Returning preserves the previous list's filters and position in the intended native app. Do not add a navigation destination for each button, loading state, or confirmation.

| ID / screen family | Goal and rationale | Main action and result | Visual priority |
|---|---|---|---|
| S01 Journal | Find saved dreams and start capture; serves R1 and J1–J3/J11. Search and filters belong with the results they change. | **+ Record Dream** opens S02 in create mode. A row opens S03. | Dream list; capture action; search/filter controls. |
| S02 Dream Editor | Create or edit one dream using the same form; serves R1/R3/J5. | **Save Dream** commits and opens S03. Cancel preserves a new draft or abandons edits to an existing record. | Dream text; Save Dream; optional fields and voice controls. |
| S03 Dream Detail | Read the saved dream and its interpretation together; serves J2/J4/U1/U4. | **Conversation** opens S04 for this dream. **Edit Dream** reuses S02. | Your Dream; visible AI Analysis; Conversation. |
| S04 Conversation | Ask a follow-up with visible tone and perspective choices; serves U2/U3. | **Send** displays fixed sample replies for the sample question. **Save as Life Note** opens the shared note form. | Conversation and role labels; composer/Send; tone/perspectives. |
| S05 Visuals | Generate, review, keep, and remove images in one workspace; serves U5–U7/J12. | **Generate Image** reveals an unkept sample result. **Keep Image** adds a version. | Scene input and result; primary state-specific action; kept versions. |
| S06 Patterns | Browse recurring features and inspect/correct their evidence without a chain of small screens; serves J7–J10. | Read the selected pattern and supporting dreams together. Inline name and group controls correct the pattern. | Pattern list or selected pattern; supporting dreams/counts; List/Garden and corrections. |
| S07 Life Notes | Browse dated context and use a shared create/read/edit form; serves L1–L3/U3. | **+ Add Note** opens the shared form. A row opens its read mode; **Edit** enters edit mode. | Note list or selected text; Add/Save action; AI-use status. |
| S08 Preferences | Choose first-use defaults or change them later; serves G2/G3/L2/L3. Both entry points reuse one form with Save / Continue. | **Save / Continue** commits preferences: first use opens Journal; later use returns to the originating tab. | Plain-language explanation; three switches; commit action. |

E-DB has exactly eight screens, with no numbered sub-screens. Each integrates its related fields, actions and content. Editing, results and confirmations stay within that screen in the intended app; the static test uses moderator notes or temporary annotations for these changes.

```mermaid
flowchart TD
  A["S01 Journal"] --> B["S02 Dream Editor"]
  A --> C["S03 Dream Detail"]
  B --> C
  C --> B
  C --> D["S04 Conversation"]
  C --> E["S05 Visuals"]
  D --> F["Shared Life Note form"]
  G["S07 Life Notes"] --> F
  H["S06 Patterns"] --> C
  A --> I["S08 Preferences"]
```

Patterns and Life Notes are also reachable through the three tabs. The map shows relationships, not a required sequence. Evidence and candidate inputs are visible in S03; search and filters are visible in S01; pattern corrections stay in S06. No separate Evidence, Search Results, Rename Pattern, Save Conversation Fact, or Image Review destination is needed.

## 3. Shared CRUD rules

**Create:** The list's Add action opens an empty form. The primary button names what is saved. Require nonblank dream/note text; optional titles fall back to the first line. Default event date is today. Save creates exactly one record and prevents duplicate submissions.

**Read:** A row opens the saved record. Reading never changes the record, enables AI, or starts a new conversation. AI text is visually separate from user writing. A source link may open its current record; Back returns to the source context.

**Update:** Edit uses the same fields as Create, prefilled with current values. Save updates the same record. Cancel leaves the committed version unchanged. If edits exist, Cancel offers **Keep Editing** or **Discard Changes**. New dream text is preserved as a recoverable draft; **Discard Draft** is explicit. A successful save clears that draft. Do not make AI interpretation editable as if it were the user's dream.

**Delete:** A labeled destructive action appears on the owning record screen. Confirmation names the record and the data removed. Cancel changes nothing; Delete returns to the owning list or containing gallery. Delete Dream is shown directly on S03; native confirmation remains within that screen. Dream deletion removes its conversation, images, personal notes, comments, and recordings. Separately saved Life Notes remain. Deleting a Life Note does not delete its originating conversation. Deleting an image removes only that version.

**Small annotations:** My Notes on S03 autosaves with a Saved indicator. Analysis comments have Add, Edit, Save, Cancel, and Delete; Delete confirms. Comments belong to the displayed analysis revision. Neither My Notes nor comments is AI context by default.

## 4. Journal, capture, and analysis

S01 lists dreams newest event date first, with icon/preview, title, date, and short excerpt. The search field filters text on the same list. The filter area includes dates and tag controls; **Apply Filters** updates that list and **Clear** restores it. **Search by Meaning** is a separate explicit action available only with history permission. Meaning results are labeled separately from text matches; failure preserves text matches and the query. Empty results offer Clear. A draft row resumes S02.

S02 has text, title, date, mood, and item-level **Allow AI use**. Voice controls stay inside the editor: Record → Stop → review/edit transcript → Insert Transcript. Playback and Discard Recording accompany the stopped state. A denied microphone leaves typing available. The mockup provides a transcript review field; voice capture is outside the short study. Saving available text must not wait for AI or transcription. A recording-only capture may be saved as a pending-transcription record in the intended native app; saving never inserts an unreviewed transcript automatically.

S03 is one scrollable detail page: header/Edit; Your Dream; AI Analysis; Conversation and Generate Visuals; My Notes; Comments on Analysis; Generated Visuals. Long dream text has Read More. AI Analysis is initially expanded and read-only, with summary, key elements/tags, tentative meanings, connections, and optional reflection questions. **Sources** shows supporting excerpts below the interpretation. **Information for next analysis** separately lists candidate inputs on the same screen. These controls must not be conflated: an input is not automatically evidence for a claim.

New eligible dreams analyze automatically if the preference is On. Save opens the readable dream immediately. Processing, partial output, failure, and completed output replace the analysis area; they do not require new pages. Retry resumes the failed operation. Edits mark previous output **Outdated**; **Update Analysis** is deliberate. Changes to context or permissions mark affected output **Context changed**. Historical output remains identified as historical rather than silently rewritten. Native work must not apply a late response to a newer dream revision.

Offline native saves say **Saved on this device · Waiting to sync**. Only a successful sync may say Synced. E-DB illustrates both using a facilitator fixture; it does not run a queue. Native autosave and interruption recovery remain implementation requirements, not validated capabilities of this mockup.

## 5. Conversation and visuals

S04 keeps tone (Gentle or Direct), visible perspective checkboxes, messages, and composer together. Select at least one perspective. Each response carries its role and state. Fixed sample roles are Emotional Reflection, Pattern Perspective, and Creative Interpretation. The emotional response acknowledges the reported feeling without asserting a diagnosis. A failed role can be retried for the latest turn. Stop preserves completed replies. Conversation never edits the dream automatically.

**Save as Life Note** opens the same S07 form used for ordinary notes, with copied text and editable title/date/permission. Save requires review and returns to the conversation with **Saved to Life Notes**. Reopening a saved message's action opens its existing linked note instead of duplicating it. Later edits preserve that link. No special fact-saving destination is created.

S05 places editable scene description, style, progress, result, and kept thumbnails in one workspace. The visible scene text is the complete image input. Generate produces an unkept example; Regenerate replaces only the unkept result. Keep creates a version with its prompt/style; it does not overwrite existing versions. Selecting a kept thumbnail exposes **Set as Journal Preview** and **Delete Image**. Preview choice is a single selected version. Deleting it falls back to another kept image, or the default icon if none remain. Back returns to the same dream; kept versions appear in S03. No video control is displayed.

## 6. Patterns and Life Notes

S06 defaults to **List**; **Garden** offers the same patterns and counts in a spatial layout. Garden is a browsable dream landscape, not a game. Pattern categories include people, places, events, emotions, themes, and connections. Count distinct supporting dreams, not mentions. At least two eligible dreams are needed to call a feature recurring.

S06 presents the selected pattern with its explanation, count and source excerpts. Tapping an excerpt's dream opens S03; Back restores the expanded pattern. The correction area on S06 includes a name field and group-assignment controls for splitting. Rename updates the label; Cancel preserves it. Split assigns each evidence unit to one or both named groups, requires nonempty groups and changed membership, and shows a membership preview before Save. A resulting one-dream group is labeled **1 dream · Not yet recurring**, not presented as an established recurring pattern. Corrections do not change dream text. **Hide Pattern** removes it from the active list; a Dismissed filter permits Restore. Neither action deletes dreams.

S07 lists notes newest event date first, with title/first line and excerpt. Its **Use Life Notes for analysis** switch edits the same category preference as S08. A note's read mode shows its date, text, source link if any, and item-level AI status. Add and Edit share the form. Saving a note created from the list returns to the list; saving one edited from its detail returns to that detail; saving from conversation returns to conversation. Source-linked navigation returns to the originating source after closing. Deleting requires confirmation and returns to the note list.

## 7. Permissions and evidence

Defaults: automatic analysis On; dream-history context Off; Life Notes context Off. Individual dreams and notes are eligible by default, but category permission is also required to use other dreams/notes. The current dream may be analyzed alone when history and notes are Off; its own item exclusion blocks AI use. Reading, text search, filters, and CRUD do not require AI permission.

First-use S08 explains these defaults and supports **Record First**. Quick captures made before preferences are committed remain saved without processing; completing setup queues eligible captures according to the selected preferences. Later permission changes affect future requests and do not silently rerun old analyses. Item exclusion overrides category On. Source edits/deletions or permission changes make affected outputs historical/context-changed and prevent use of invalid context in new work. A deleted source link says Source unavailable. Existing saved writing is not deleted by disabling AI.

Before a manual context-dependent request, an inline input preview identifies allowed records; the action area shows a short input summary. Automatic analysis follows the preferences already reviewed, without a blocking confirmation for every save. Images use the visible scene prompt only. Pattern results derived from disallowed history are unavailable while history access is Off; saved dreams remain browsable.

## 8. Native presentation and prototype boundaries

Use familiar iOS forms, navigation bars, tab bars, sheets, destructive confirmations, and readable system typography. Provide descriptive control labels, generous touch areas, scrolling, and text/status cues alongside color. Avoid nested horizontal scrolling and tiny icon-only actions. The minimal E-DB uses static fields and control shapes to express these native intentions; it is not a native accessibility or layout certification.

E-DB exposes the controls required by E-TA across eight static screens. The moderator may cover sample results until requested and annotate intended changes without introducing additional screens. These annotations are facilitator outcomes, not participant actions. Native persistence, microphone permission, real AI quality, backend sync, and screen-reader behavior need later device testing. Source text, inference, generated images, and demonstration status must stay distinguishable throughout.

## Appendix A. StoryMap feature reference and screen mapping

### A.1 How to read the identifiers

The identifiers used in this specification refer to the feature cards in the supplied DreamLog StoryMap. They provide traceability between product requirements and the screens that support them; they are not screen numbers or implementation sequence numbers.

| Prefix | StoryMap stage / classification |
|---|---|
| G | Getting Started |
| R | Recording a Dream |
| J | Keeping the Journal |
| U | Understanding a Dream |
| L | Adding Life Context |
| X | Deferred Stretch features |

A range includes every identifier between its endpoints. For example, **J1–J3/J11** means **J1, J2, J3, and J11**. Screen identifiers **S01–S08** refer to the reusable screen families defined in Section 2. Multiple features may share a screen, and one feature may involve several screens. Research-question and task identifiers in E-TA are separate from these feature identifiers.

**Skeletal** identifies the core StoryMap layer. **MVP** identifies the additional features included in the base scope. Together, these comprise **28 base cards: 19 Skeletal and nine MVP**. The four **Stretch** cards are deferred and have no controls in this prototype. G1 is facilitator preparation, rather than an end-user interaction.

### A.2 Base feature reference

The screen mapping below specifies the intended interaction location. It does not establish that a live service, native behavior, or participant test has been implemented or completed. The behavior and prototype limits in Sections 3–8 remain applicable.

| ID | StoryMap feature | Level | Interaction requirement / primary screen location |
|---|---|---|---|
| G1 | Start the server | Skeletal | Facilitator prepares the test environment. No participant screen; E-DB runs locally without a backend. |
| G2 | Set up the journal on first launch | Skeletal | S08: review automation and context choices, then Continue; Record First permits capture before setup is completed. |
| G3 | Open settings | Skeletal | S01, S06, or S07 → S08: review and change preferences, then return to the originating tab. |
| R1 | Type and save a dream | Skeletal | S01 → S02 → S03: enter text and save one dream; recover unfinished text through the draft entry. |
| R2 | Sync queued dreams when the connection returns | Skeletal | S03: distinguish a local save awaiting sync from a confirmed synced state in implementation; synchronization is not exercised by this static study. |
| R3 | Record voice and get an editable transcript | MVP | S02: record, stop, review/correct, and insert a transcript within the same editor. E-DB uses a sample transcript. |
| J1 | Browse the dream journal | Skeletal | S01: display dreams newest first with an icon or preview, title, date, and excerpt. |
| J2 | Reopen a saved dream | Skeletal | S01 → S03: select a dream to read its saved text and analysis. Supporting-dream links may also open S03. |
| J3 | Filter the journal by date or tag | Skeletal | S01: use inline filters, apply dates/tags to the existing list, and clear them without a separate results page. |
| J4 | Generate an AI summary and tags for a dream | Skeletal | S03: show summary and extracted elements/tags in the analysis area, with processing and failure states. Output is a fixture in E-DB. |
| J5 | Edit a saved dream | Skeletal | S03 → S02 → S03: reuse the dream form, update the same record, and mark prior analysis Outdated. Cancel preserves the committed record. |
| J6 | Delete a dream with confirmation | Skeletal | S03: Delete Dream → inline confirmation; remove the dream and its owned data, retain separately saved Life Notes, and return to S01. |
| J7 | Recurring patterns with counts and evidence | Skeletal | S06: display patterns and distinct-dream counts; read supporting excerpts in place. A recurring pattern requires at least two eligible dreams. |
| J8 | Rename a pattern | Skeletal | S06: Edit Pattern uses the inline correction area; saving changes the label without changing supporting dream text. |
| J9 | Dismiss a pattern | Skeletal | S06: Hide Pattern removes it from the active view without deleting dreams; the Dismissed view provides Restore. |
| J10 | Split a pattern | Skeletal | S06: the correction area assigns evidence to named groups and previews membership before saving. One-dream groups are labeled not yet recurring. |
| J11 | Search the journal in natural language | MVP | S01: Search by Meaning displays labeled meaning matches when history permission allows; text search remains available after a meaning-search failure. |
| J12 | Set an image as the dream's preview | MVP | S05: select a kept version and set it as the Journal preview; S01 reflects the choice. Deleting that version triggers a preview fallback. |
| U1 | Automatic dream analysis with its sources | Skeletal | S08 controls automation; S03 shows analysis and visible supporting sources beneath the saved dream. Interpretations remain tentative. |
| U2 | Ask a follow-up question about a dream | MVP | S03 → S04: choose tone and perspectives, send a question, and inspect labeled panel replies without altering saved dream text. |
| U3 | Save a fact from a discussion | MVP | S04 → shared S07 note form: review/edit copied content before saving a linked Life Note. Saving a statement does not verify that it is factually true. |
| U4 | Include similar earlier dreams in analysis | MVP | S08 controls history permission; S03 exposes eligible earlier dreams in the next-analysis input preview. Candidate inputs are separate from claim-supporting sources. |
| U5 | Generate an image of a scene | MVP | S03 → S05: edit the complete scene description, choose a style, and generate an unkept result in the same workspace. E-DB displays a placeholder. |
| U6 | Keep an image version | MVP | S05: Keep Image adds a version without overwriting existing kept images; S03 provides access to the saved visuals. |
| U7 | Delete an image version | MVP | S05: confirm deletion of one version while preserving the dream and other versions. |
| L1 | Add a dated life note | Skeletal | S07: Add Note opens the shared form for text, optional title, date, and item permission. Saved notes can be read, edited, and deleted. |
| L2 | Include life notes in a dream's analysis | Skeletal | S07 or S08 controls category permission; S03 shows eligible notes in the input preview. Permission changes do not silently rerun earlier analyses. |
| L3 | Exclude a dream or note from AI use | Skeletal | S02/S03 controls dream eligibility; the S07 note form/detail controls note eligibility. Exclusion prevents future AI use while keeping the record readable. |

### A.3 Deferred features

| ID | StoryMap feature | Level | Scope decision |
|---|---|---|---|
| X1 | Generate a short video of a scene | Stretch | Deferred; S05 provides image controls only. |
| X2 | Turn the weekly check-in on or off | Stretch | Deferred; no weekly check-in setting. |
| X3 | Receive the weekly check-in reminder | Stretch | Deferred; no reminder or notification flow. |
| X4 | Submit a weekly check-in | Stretch | Deferred; no weekly check-in form. |

### A.4 Traceability rule

Use these identifiers consistently in E-DA, E-DB, and E-TA. Combining related features into one screen does not remove their requirements. Conversely, a feature reference does not require a dedicated page: search and filtering remain in Journal, source evidence appears within Dream Detail, pattern corrections share one inline area, and ordinary or conversation-derived Life Notes share one form. Feature coverage, implemented behavior, and usability-test evidence must be reported separately.
