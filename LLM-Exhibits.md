# LLM Exhibits

> This page follows the current local `EGMScoping.md`. Its E-E/E-F/E-G full texts, audit, and interleaved summaries are reproduced below without rewriting. The remaining full exhibits are copied verbatim from `egm_docs/`.

## Source status

| Material | Source and status |
| --- | --- |
| E-A through E-D and G-A through G-C full texts | Current files in `egm_docs/`, reproduced below. |
| E-E, E-F, E-G full texts, audit, and summaries | Current `EGMScoping.md`, reproduced below. |
| G-D and G-E full texts | The files in `egm_docs/` review an earlier A/B/F scope. Current G-D/G-E full texts matching the new C/B/A audit are not available. Older files are retained in a clearly labeled appendix. |

## Full Scope Exhibits

### E-E.md - Full Text

# Scope Evaluation Output

**Target Capacity (T):** 5 Rigorous Features

## Top 3 Base Scopes

### Arc C: Compare Dream History, Discover Recurring Patterns, and Inspect Their Evidence

- **Score:** 35.0
- **Weight:** 70
- **Nodes:** 6
- **Features:** `persistent_entity_and_theme_grouping`, `dream_source_and_output_version_tracking`, `context_permission_filtering`, `semantic_dream_matching`, `dream_history_aggregation`, `ai_summary_and_tag_extraction`

### Arc B: Explore a Dream through Contrasting AI Perspectives and Continue the Discussion

- **Score:** 20.0
- **Weight:** 40
- **Nodes:** 6
- **Features:** `context_permission_filtering`, `persona_reply_coordination`, `dream_source_and_output_version_tracking`, `ai_reflection_api`, `dream_and_personal_context_retrieval`, `persistent_forum_thread_context`

### Arc A: Capture a Dream, Organize Its Account, and Continue Personal Reflection

- **Score:** 16.7
- **Weight:** 100
- **Nodes:** 10
- **Features:** `speech_to_text_api`, `dream_source_and_output_version_tracking`, `microphone_audio_capture`, `response_source_linking`, `ai_summary_and_tag_extraction`, `persistent_ai_job_management`, `context_permission_filtering`, `ai_reflection_api`, `dream_and_personal_context_retrieval`, `persistent_conversation_context`

## Stretch Goal Expansions

### Base: Arc C — Compare Dream History, Discover Recurring Patterns, and Inspect Their Evidence

- **Stretch Goal 1:** Arc A: Capture a Dream, Organize Its Account, and Continue Personal Reflection
- **Cost:** 7 net-new nodes
- **New features:** `speech_to_text_api`, `microphone_audio_capture`, `response_source_linking`, `persistent_ai_job_management`, `ai_reflection_api`, `dream_and_personal_context_retrieval`, `persistent_conversation_context`

- **Stretch Goal 2:** Arc D: Creatively Reimagine a Dream through AI Reflection and Generate a Visual
- **Cost:** 1 net-new node
- **New feature:** `visual_generation_api`

### Base: Arc B — Explore a Dream through Contrasting AI Perspectives and Continue the Discussion

- **Stretch Goal 1:** Arc C: Compare Dream History, Discover Recurring Patterns, and Inspect Their Evidence
- **Cost:** 4 net-new nodes
- **New features:** `semantic_dream_matching`, `persistent_entity_and_theme_grouping`, `dream_history_aggregation`, `ai_summary_and_tag_extraction`

- **Stretch Goal 2:** Arc A: Capture a Dream, Organize Its Account, and Continue Personal Reflection
- **Cost:** 5 net-new nodes
- **New features:** `speech_to_text_api`, `microphone_audio_capture`, `response_source_linking`, `persistent_ai_job_management`, `persistent_conversation_context`

### Base: Arc A — Capture a Dream, Organize Its Account, and Continue Personal Reflection

- **Stretch Goal 1:** Arc D: Creatively Reimagine a Dream through AI Reflection and Generate a Visual
- **Cost:** 1 net-new node
- **New feature:** `visual_generation_api`

- **Stretch Goal 2:** Arc C: Compare Dream History, Discover Recurring Patterns, and Inspect Their Evidence
- **Cost:** 3 net-new nodes
- **New features:** `semantic_dream_matching`, `persistent_entity_and_theme_grouping`, `dream_history_aggregation`

Concise explanation
Reading note: T = 5 is the target. Bases C and B each have 6 nodes; A has 10. Scores and selections are reproduced
from the supplied output. All three exceed T and are alternative scopes, not confirmed capacity-compliant selections.

### E-F.md - Full Text

# Stretch Goal 1

## Base: Arc C — Compare Dream History, Discover Recurring Patterns, and Inspect Their Evidence

- **Stretch Goal 1:** Arc A: Capture a Dream, Organize Its Account, and Continue Personal Reflection
- **Cost:** 7 net-new nodes
- **New features:** `speech_to_text_api`, `microphone_audio_capture`, `response_source_linking`, `persistent_ai_job_management`, `ai_reflection_api`, `dream_and_personal_context_retrieval`, `persistent_conversation_context`

## Base: Arc B — Explore a Dream through Contrasting AI Perspectives and Continue the Discussion

- **Stretch Goal 1:** Arc C: Compare Dream History, Discover Recurring Patterns, and Inspect Their Evidence
- **Cost:** 4 net-new nodes
- **New features:** `semantic_dream_matching`, `persistent_entity_and_theme_grouping`, `dream_history_aggregation`, `ai_summary_and_tag_extraction`

## Base: Arc A — Capture a Dream, Organize Its Account, and Continue Personal Reflection

- **Stretch Goal 1:** Arc D: Creatively Reimagine a Dream through AI Reflection and Generate a Visual
- **Cost:** 1 net-new node
- **New feature:** `visual_generation_api`

Concise explanation
Reading note: Each base is an alternative scope. Costs count new component types, not effort. C adds A at 7 nodes; B
adds C at 4; A adds visuals at 1. Extension failures must leave the base workflow usable.

### E-G.md - Full Text

# Stretch Goal 2

## Base: Arc C — Compare Dream History, Discover Recurring Patterns, and Inspect Their Evidence

- **Stretch Goal 2:** Arc D: Creatively Reimagine a Dream through AI Reflection and Generate a Visual
- **Cost:** 1 net-new node
- **New feature:** `visual_generation_api`

## Base: Arc B — Explore a Dream through Contrasting AI Perspectives and Continue the Discussion

- **Stretch Goal 2:** Arc A: Capture a Dream, Organize Its Account, and Continue Personal Reflection
- **Cost:** 5 net-new nodes
- **New features:** `speech_to_text_api`, `microphone_audio_capture`, `response_source_linking`, `persistent_ai_job_management`, `persistent_conversation_context`

## Base: Arc A — Capture a Dream, Organize Its Account, and Continue Personal Reflection

- **Stretch Goal 2:** Arc C: Compare Dream History, Discover Recurring Patterns, and Inspect Their Evidence
- **Cost:** 3 net-new nodes
- **New features:** `semantic_dream_matching`, `persistent_entity_and_theme_grouping`, `dream_history_aggregation`

Concise explanation
Reading note: Costs are incremental after Stretch Goal 1. C + A adds visuals at 1 node; B + C adds A at 5; A + visuals
adds C at 3. Shared job management and history aggregation must support each consuming workflow.

---

# Audit Trail

## One-Page Exhibit Audit

*Changes and outcomes across E-A through E-G.*

**Review mapping:** G-A reviews E-A; G-B reviews E-B; G-C reviews E-C; G-D reviews E-E using E-C/E-D as context; G-E reviews E-F and E-G. E-D incorporates selected G-C feedback.

| Exhibit Name | Key Criticisms Identified | Adjustment Made | Final Outcome |
| --- | --- | --- | --- |
| E-A.md | G-A: Forgetting is not demand; counts overstate priority; distress and dissatisfaction vary. | Clarified motivation and provisional rank; narrowed distress; qualified P5; acknowledged enjoyment. | Five pain points retained; evidence and motivation distinguished. |
| E-B.md | G-B: Forum demand is inferred; journal undervalued; ranking is not a build order; creative value differs from insight. | Added core-experience caveat, standalone journal value, forum comparison, continuity advantage, and interpretation limits. | Nine features retained; ranking and structure preserved with clearer uncertainty. |
| E-C.md | G-C: Weak recurring loop; forum overlaps chat; context model unclear; post-save choices crowded. | E-C preserved. E-D adds the loop, contrasting forum views, confirmed context, simpler save state, and success checks. | Design clarified in E-D; all three levels retained. |
| E-D.md | G-C informed refinement of E-C: prioritize core; integrate patterns; clarify deletion and media scope. No separate direct review. | Finalized seven features; patterns embedded in detail/chat; deletion is a system rule; sleep/video secondary; four tabs justified. | Cohesive final design; sleep and video kept in scope, images first. |
| E-E.md | G-D: Required dependencies need clear completion; storage alone is not rigorous; permissions and consistency must be explicit. | Specified retrieval, lifecycle, provenance, grouping, and permission responsibilities; excluded ordinary CRUD; distinguished shared components. | Final C/B/A counts: 6/6/10; scores: 35/20/16.7. All exceed T. Formal articulation points remain unproven. |
| E-F.md | G-E: Shared architecture can propagate retries, stale results, permission failures, or pattern-state corruption. | Accepted independent jobs, stable identities, per-thread permissions, and separate retrieval/grouping state. | C-to-A: 7 nodes; B-to-C: 4; A-to-D: 1. Reuse requires workflow-specific validation. |
| E-G.md | G-E: SG2 prerequisites matter; cached context, derived state, and delayed processing can compromise the base. | Apply source checks, permission checks, cancellation, and isolated scheduling across resumed reflection, patterns, and visuals. | After SG1: C-to-D costs 1; B-to-A costs 5; A-to-C costs 3. Failures must not disable the base. |

---

# Interleaved Exhibit Summaries

## E-A - Interview Pain Points

*Reviewed by G-A*

### Purpose

Identify the problems most closely related to preserving and reflecting on dreams. The ranking uses documented participant frequency, with importance breaking ties, and explicitly treats that order as provisional.

### Main findings

Five ranked problems remain: fading dream details (4/6 documented accounts); unanswered personal questions (3/6); unsettling dreams and reassurance needs (3/6); limited or discouraging responses (2/6); and sensitive content that is difficult to disclose (2/6). The proposal reports 6/6 for forgetting, while participant-level evidence supports four.

### Important distinctions

Forgetting does not imply demand for a recording app. The opportunity is preserving dreams users care about. P3 does not value recording; P6 selectively shares interesting dreams. The broader unanswered-question problem includes P5, while explicit criticism of search or AI comes from P1 and P2. P4 seeks reassurance without reporting the same continuing effects as P1 and P3.

### Scope implication

Relevant, private reflection and timely capture are the clearest opportunities. Continuity, fragmented recording, and pattern discovery are related gaps with less direct evidence. Sleep integration and visuals are proposed benefits rather than established pain points. Enjoyment can motivate use without dissatisfaction.

### Review outcome

G-A led to small wording changes about motivation, uncertainty, emotional variation, and P5. The five-point structure and ranking remained intact.

## G-A - Review of Pain-Point Identification

*Feedback on E-A*

### Overall assessment

The reviewer finds E-A usable and grounded. It separates participant evidence from proposed solutions, retains a conservative forgetting count, and distinguishes unresolved questions from explicit criticism of AI.

### Key criticisms

Four reports of forgetting do not establish four willing users. Frequency should not determine product priority by itself. Emotional-distress language should distinguish lasting effects from a desire to understand nightmares. P5 offers an opportunity for richer responses, but the degree of dissatisfaction is unclear.

### Recommended adjustments

Preserve personally meaningful dreams rather than treating all forgetting as a problem. Qualify the ranking and consider motivation and consequences. Narrow the distress statement and avoid claiming the app reduces fear. Recognize that enjoyable conversations and creativity are positive reasons to use the app.

### What was adopted

E-A now says the counts describe experiences rather than app demand. Its ranking is provisional, P4 is distinguished from P1/P3, P5 is qualified, and creative enjoyment is acknowledged. These are targeted clarifications, not a rewrite.

### Resulting direction

The review supports keeping the original pain-point inventory while improving the interpretation of frequency, user motivation, and emotional support.

## E-B - Features and Desired User Value

*Reviewed by G-B*

### Purpose

Translate desired value into nine possible features. Preferences are inferred from needs and behaviors; participants did not rank the features. The proposed advantage is keeping capture, personal context, and later reflection together.

### Feature priorities

The order is voice capture; personal reflection; private AI forum; pattern finder; searchable journal; image/video generation; optional recall questions; selective sharing and optional real community; and sleep integration. Close positions are approximate, not a delivery schedule.

### User-value connections

Features address preserving meaningful dreams, understanding personal connections, feeling supported, discussing sensitive experiences privately, enjoying unusual experiences, and revisiting history. The forum combines varied perspectives and engagement, while pattern finding makes history useful over time. Neither format is directly validated by the interviews.

### Design boundaries

Capture, journal, and reflection form the clearest core. A journal is valuable independently and should precede history-dependent features. Visuals are creative interpretations and can succeed through enjoyment without improved insight. Sleep integration has limited direct support. A real community and AI personas meet different social needs.

### Review outcome

G-B prompted stronger caveats, explicit journal value, a forum-versus-chat comparison, and clearer continuity and interpretation claims. The nine-feature structure was retained.

## G-B - Review of Feature Priorities

*Feedback on E-B*

### Overall assessment

The reviewer supports the connection between user value and concrete features. Plain English, inferred-demand labels, privacy distinctions, and low priority for sleep integration are strengths.

### Key criticisms

The forum bundles several possible benefits into a relatively confident ranking. The journal deserves weight as a complete experience and dependency. A numbered list can imply precision absent from the evidence. The advantage over existing memos, messages, and general AI needs to be explicit.

### Recommended adjustments

Compare private conversation with multiple AI personas. Treat capture, journal, and reflection as the core. Distinguish evidence strength from product priority, and show why combining capture, context, and reflection is useful. Keep creative enjoyment separate from claims of psychological insight.

### What was adopted

E-B retains its order but calls it approximate and not a build sequence. It adds the journal’s standalone value, forum validation, and the continuity advantage. It explicitly avoids true-meaning claims and accepts creative enjoyment as a valid outcome.

### What was not adopted

The suggested restructuring into new priority groups was not applied, preserving the requested document structure. The review informs E-B; it is not feedback on E-C.

## E-C - Mobile App Design

*Reviewed by G-C; finalized through E-D*

### Purpose

Design a private mobile journal around capture, revisiting, reflection, and exploration. AI is optional: a user can save a fragment and leave. The original dream account remains separate from generated material.

### Functional levels

Basic functionality manages dream records. Advanced functionality provides voice capture, summaries/tags, recall prompts, personal reflection, and sleep integration. Novel functionality supplies the private AI forum, pattern finder, and image/video studio.

### Software experience

Four tabs organize Journal, Forum, Patterns, and Settings, with a prominent recording action. Voice/text saving precedes processing. Reflection begins with a user goal, uses permitted context, and allows corrections. Forum threads offer persona viewpoints. Patterns show source dreams and editable matches. Visuals are labeled creative interpretations.

### Privacy and reliability

Records and conversations are private by default; sharing previews the selected output. Context used by AI is inspectable. Processing failures preserve source records. Deletion excludes records from retrieval and patterns and removes associated outputs; exports remain outside the app’s control.

### Review outcome

G-C found the concept coherent but asked for a clearer recurring loop, sharper forum distinction, clearer personal-context management, and stronger hierarchy. E-C was preserved, and selected improvements were incorporated into E-D.

## G-C - Review of Mobile App Design

*Feedback on E-C; informs E-D*

### Overall assessment

The reviewer values optional AI and separation of original records from generated content. The concern is that many reasonable features dilute the central reason to return.

### Product criticisms

Connect morning capture to later reflection and eventual patterns. Distinguish the forum through simultaneous contrasting viewpoints. Avoid crowding the post-save state with AI actions. Define how personal notes, inferred context, and past conversations become permitted information.

### Architecture and scope suggestions

Embed related dreams within records and reflection, not only a Patterns tab. Treat deletion of derived outputs and indexes as a system requirement. Add simple success indicators. De-emphasize sleep integration and video until core value is clear. Consider reducing permanent tabs.

### What was adopted in E-D

The final design states a recurring loop, adds Done/Add details after saving, requires approval for suggested life notes, integrates related records, strengthens the forum, and adds consistency requirements and indicators of value.

### Selective decisions

All seven final features and four tabs were retained. Forum supports resuming threads across sessions; sleep and video remain secondary capabilities, with images first. The review guided a new finalized exhibit rather than a direct rewrite of E-C.

## E-D - Final Feature Specification

*Finalizes E-C using selected G-C feedback*

### Product story

DreamLog combines capture, personal context, and reflection in one lasting history. The optional loop is capture, save, return, reflect or create, then discover connections. A saved dream remains a complete use of the app.

### Final feature set

Seven features span the three levels: dream journal/CRUD; voice capture and lightweight organization; personal reflection; sleep integration; private AI forum; pattern finder; and image/video studio. Privacy, context controls, and selective sharing are shared requirements.

### Cohesive design

Journal is the home and dream detail is the common entry point. Forum collects resumable private AI threads. Patterns shows broader history. Post-save is intentionally simple. Confirmed life notes are distinct from AI suggestions. The forum presents contrasting viewpoints, and related dreams appear inside reflection and record detail.

### State and evidence

Generated outputs stay separate from original accounts. Edits mark affected outputs as outdated; deletion excludes records and late results from restoring content. Pattern evidence comes from recorded accounts, not generated visuals. Context is controlled and inspectable, while sleep associations remain exploratory.

### Delivery and review role

Capture, journal, and reflection come first; forum/images, patterns, sleep, and video extend them. E-D is the design context for G-D’s architectural review, not a separately reviewed scope calculation.

## E-E - Base Scopes and Full Script Results

*Architectural evaluation; reviewed through G-D*

### Purpose

Record the supplied scope evaluation at target capacity T = 5, with three alternative base scopes and two sequential expansions per base. Basic CRUD and screens are outside the rigorous-feature count.

### Top three bases

C discovers recurring dream patterns and inspectable evidence: score 35.0, weight 70, 6 nodes. B explores contrasting AI perspectives in a continued forum discussion: score 20.0, weight 40, 6 nodes. A combines capture, organized accounts, and personal reflection: score 16.7, weight 100, 10 nodes.

### Stretch selections

For C, SG1 adds A with 7 nodes and SG2 adds visual generation D with 1. For B, SG1 adds C with 4 nodes and SG2 adds A with 5. For A, SG1 adds D with 1 node and SG2 adds C with 3. These are the supplied final selections, reproduced without replacing them with another computed ordering.

### Architecture interpretation

Persistent AI job management serves capture and visual generation; history aggregation supports dream comparisons. Specialized APIs remain separate. Retrieval, permissions, provenance, and source consistency govern history-based AI. Matching proposes connections while grouping preserves accepted identities and corrections.

### Capacity and limits

Every reported base exceeds T. The supplied script scores weight divided by one plus distance from T; it ranks proximity rather than enforcing a hard limit. Node costs measure new component types, not implementation effort. Formal articulation points still require an explicit graph.

## G-D - Review of Architectural Node Classifications

*Feedback on E-E; E-C/E-D provide design context*

### Overall assessment

The review evaluates voice capture, history-based reflection, and recurring-pattern discovery. These deliver product value, but a rigorous component is not automatically pivotal: the exact completion condition determines whether removing it blocks the workflow.

### Capture and reflection

Microphone and API dependencies qualify directly. Durable jobs need restart recovery, retries, and obsolete-result rejection. Reflection retrieval must do more than load one record; permission enforcement must cover retained context. Provenance records actual supplied sources, and resumable context includes corrections rather than message CRUD alone.

### Pattern pipeline

Define extraction, semantic candidate matching, persistent groups, and evidenced aggregation separately. Preserve user decisions through recomputation. Filter excluded records and refresh evidence after edits or deletions. Avoid counting the same grouping work twice.

### Applied architectural principles

The final scope distinguishes shared processing infrastructure from specialized APIs, and retains explicit permissions, provenance, and derived-output consistency where required. Ordinary CRUD remains outside the counts. Components must satisfy their contracts rather than merely carry rigorous-sounding names.

### Remaining limits

Target capacity is not a reason to force node counts. Provider choices and detailed implementation remain open. Required-component sets support practical dependency analysis, but formal articulation points need a defined architecture graph.

## E-F - Stretch Goal 1

*Expansion contracts informed by G-E*

### Purpose

Describe the first extension for each alternative base. Costs are set differences from that base, not cumulative budgets or development estimates.

### Base C to A: 7 nodes

The pattern base adds voice capture and continued reflection. New components are speech-to-text, microphone capture, response source linking, persistent AI jobs, reflection API, personal-context retrieval, and persistent conversation context. Pattern extraction and source controls are reused.

### Base B to C: 4 nodes

The forum base adds semantic matching, persistent entity/theme grouping, history aggregation, and summary/tag extraction. Existing permissions and source consistency apply to pattern evidence as well as conversations.

### Base A to D: 1 node

Capture and reflection already supply AI scene development, recoverable jobs, and version tracking. Visual generation adds its specialized API. Generated material remains separate from factual dream records and pattern evidence.

### State-management requirements

Capture, conversations, patterns, and visuals need independent failure boundaries. Retries preserve stable identities and reject obsolete results. Permissions apply before AI processing and on resumption. Shared components require additional behavior and validation even when few new nodes are introduced.

## E-G - Stretch Goal 2

*Sequential expansions; contracts informed by G-E*

### Purpose

Describe the second extension after each first stretch goal is integrated. Each listed cost is incremental against the base plus SG1.

### Base C plus A to D: 1 node

The combined history, capture, and reflection scope supplies scene development, job recovery, and source tracking. A visual-generation API adds creative expression. Delayed or cancelled jobs must not restore deleted records or become factual pattern input.

### Base B plus C to A: 5 nodes

Add speech-to-text, microphone capture, response source linking, persistent AI jobs, and persistent one-to-one conversation context. Forum context and personal conversation context remain distinct components. Capture failures must not disable existing forum or pattern access.

### Base A plus D to C: 3 nodes

Add semantic matching, persistent entity/theme grouping, and history aggregation. Existing extraction and source controls feed this pipeline. Accepted merges, splits, and rejected matches survive recomputation; evidence uses current permitted source accounts.

### Scope boundaries

Low net-new counts reflect reuse, not completion of a whole user experience for free. Permissions, provenance, edit/delete handling, job isolation, and generated-content separation remain acceptance requirements. Sleep integration remains a separate optional feature, outside the reported winning expansions.

## G-E - Review of Stretch-Goal Leverage

*Feedback on E-F and E-G; E-C provides design context*

### Overall assessment

Shared architecture provides leverage only when extension failures cannot compromise the base. The review treats bases as alternatives and stresses that component overlap is not zero effort, zero risk, or proof that all full-product capabilities exist.

### Capture and conversation risks

Reflection can accidentally block capture or attach delayed responses to edited sources. Retried turns can duplicate output. Goals and context must be scoped to each conversation, and resumable state must handle interruption and permissions rather than simply reload messages.

### History and pattern risks

Retrieval can surface outdated or excluded content. Cached summaries can indirectly reintroduce disallowed information. Search must not overwrite accepted pattern decisions. Source revisions, retained context, and eligibility must be rechecked at relevant processing boundaries.

### Accepted requirements

Use stable source and request identities, safe retries, current-revision checks, per-thread context choices, and separate scheduling. Only accepted transcripts feed pattern processing. Capture and existing retrieval remain usable during API outages. The same lifecycle principles apply to delayed visual jobs.

### Final interpretation

The feedback establishes contracts for architectural reuse rather than extra nodes for every requirement. The scope documents reproduce the selected expansions and numerical costs; workflow-specific behavior and failure cases still need implementation validation.

---

## Other Current Full Exhibits

### E-A.md — Full Text

*Verbatim from `egm_docs/E-A.md`.*

# E-A: DreamLog Interview Pain Points

The pain points below are ranked by how many participants described them, with importance used to break ties. Importance reflects their impact on users and their relevance to DreamLog’s goal of helping people preserve and reflect on dreams. Counts refer to the six interviewees; one person may appear under several pain points. The order is provisional: frequency alone does not establish product priority, which also depends on motivation and the impact of a problem.

## Ranked pain points

| Rank | Pain point | Participants | Importance | Related value proposition |
| --- | --- | --- | --- | --- |
| 1 | Dream memories and details disappear before they can be preserved | 4/6: P3, P4, P5, P6* | Very high | Fast dream capture; lasting dream history |
| 2 | Existing interpretations leave personal questions unanswered | 3/6: P1, P2, P5 | High | Personal dream analysis; discussion from different perspectives |
| 3 | Unsettling dreams can prompt fear or a need for reassurance | 3/6: P1, P3, P4 | High | Supportive reflection; personal dream analysis |
| 4 | Other people’s responses provide little support or discourage further sharing | 2/6: P1, P5 | High | Responsive discussion; emotionally supportive reflection |
| 5 | Sensitive dreams are difficult to discuss with other people | 2/6: P2, P4 | High | A private space for reflection |

*The proposal reports rapid forgetting in 6/6 interviews. Four participants’ accounts explicitly describe it, so the ranking uses the more conservative count. This counts people reporting forgetting, not people wanting a recording app.*

### 1. Dream memories and details disappear before they can be preserved

Dream details can disappear within seconds or during ordinary morning activities. Users may even forget parts of a dream while telling someone about it. What remains may be an emotion or a few memorable elements rather than the full experience.

- **P3:** Forgets dreams within seconds of waking, although strongly emotional dreams remain memorable.
- **P4:** Forgets dreams after washing up and tries to jot them down quickly. Some details, including characters, are harder to remember.
- **P5:** Forgets dreams after about two to three hours and uses conversations about impressive dreams as records.
- **P6:** Loses details while retelling dreams.

> “I would forget about details in the dream when I’m telling others.” — P6

**Why it matters:** Lost details cannot easily be recovered for later reflection or sharing. Timely capture is valuable when users want to preserve a particular dream: P3 does not value recording, while P6 mainly shares selected interesting dreams. DreamLog’s opportunity is to preserve dreams users care about.

### 2. Existing interpretations leave personal questions unanswered

Users want to understand how dreams relate to their concerns, thoughts, and real-life experiences. Existing explanations may miss the question they care about or suggest connections that do not fit their lives.

- **P1:** Is dissatisfied with search and AI responses because they do not understand the concern behind the question.
- **P2:** Receives both reasonable and inaccurate explanations, and attributes some inaccuracies to AI’s lack of knowledge about their life.
- **P5:** Remains unsure how dreams reflect their thoughts and needs and wants to understand themselves better.

> “[I’m] not satisfied with their response. [The AI] just doesn’t understand my intent.” — P1

**Why it matters:** An explanation is useful only if it addresses the user’s actual question and feels relevant to their experience. This supports personal analysis and room to explore different perspectives.

**Count distinction:** Three participants describe unanswered personal questions. Two—P1 and P2—explicitly criticize existing search or AI interpretations. P5 is included for unresolved questions, rather than dissatisfaction with AI.

### 3. Unsettling dreams can prompt fear or a need for reassurance

Dreams can leave emotional effects after waking or prompt a desire to understand unsettling experiences. P1 and P3 describe continuing effects; P4 seeks reassurance but reports little influence on daily life.

- **P1:** Fears an actual breakup after a relationship quarrel dream and behaves more gently toward their partner over the following two days.
- **P3:** Describes recurring nightmares, fear lasting through the morning, and lasting discomfort around similar settings.
- **P4:** Seeks explanations of nightmare scenes to reduce fear and anxiety and better understand their needs.

> “[Because of the recurring dream of being chased in long corridors,] I’m afraid of getting close to similar scenes such as dim corridors till now.” — P3

**Why it matters:** These users value making sense of unsettling experiences and feeling supported. The duration and intensity vary between participants; the interviews establish a need for reassurance, not that DreamLog will reduce fear.

P3 does not value recording or sharing dreams, so their distress alone does not indicate interest in using DreamLog.

### 4. Other people’s responses provide little support or discourage further sharing

Sharing a dream does not always lead to a helpful conversation. Brief or unfriendly responses can leave users processing their emotions alone or reluctant to share again.

- **P1:** Receives unfriendly feedback from some friends and stops sharing dreams with them.
- **P5:** Receives brief acknowledgments and processes most emotions independently. This suggests room for more engaging responses, although their level of dissatisfaction is unclear.

> “My friends would say ‘cool’. I have to digest most emotions myself.” — P5

**Why it matters:** Users may need a listener who responds with interest and care. This supports DreamLog’s value as a responsive discussion and reflection space. The interviews establish problems with response quality; they do not clearly establish delayed replies as a separate problem.

### 5. Sensitive dreams are difficult to discuss with other people

Users may want to understand a dream without revealing intimate experiences or disturbing someone else. These concerns can limit what they share and whom they approach.

- **P2:** Avoids discussing private relationship details and very frightening dreams, partly to avoid upsetting friends.
- **P4:** Turns to GPT to analyze dreams involving private content.

> “I won’t tell my friends about private things such as my relationship, or too scary dreams [because I don’t want them to have nightmares].” — P2

**Why it matters:** A private reflection space allows users to discuss content they would otherwise withhold. These accounts concern sharing with other people; they do not establish dissatisfaction with AI privacy or specific data-protection requests.

## Related gaps with less direct support

These issues relate to DreamLog’s value proposition but are less clearly established as interview pain points.

| Possible gap | What participants described | What remains unclear |
| --- | --- | --- |
| Returning to old dreams and connecting them over time | P2 sometimes wants to revisit dreams because of real-life coincidences; P5 uses chat history as a record. | Neither explicitly reports difficulty searching or comparing old records. |
| Recording complex or fragmented dreams | P2 prefers voice messages for expressing messy thoughts; P4 records quickly and remembers some details better than others. | Excessive recording effort and burdensome manual organization are not clearly reported. |
| Understanding recurring patterns | P3 describes recurring nightmares; participants also seek connections between dreams and real life. | Difficulty finding patterns is less directly described than uncertainty about what dreams mean. |

Sleep-data integration, dream images or videos, and a personalized dream landscape are proposed benefits without distinct interview pain points established here. P6’s interest in a sharing community is a desired experience rather than a complaint about an existing service. Creative enjoyment and engaging exchanges can also motivate DreamLog use, even without an unmet pain point.

## Sources

- **ShuttleCode Proposal 2026.9.24.pdf:** Pain Points, Wants & Gains, and Value Proposition (slides 5–9).
- **Findings Structure(1).docx:** P1–P6 interview summaries and findings F1–F3. Quotes retain the wording and bracketed clarifications recorded in the findings.

---

### G-A.md — Full Text

*Verbatim from `egm_docs/G-A.md`.*

# G-A: Review of E-A

E-A is a good, usable summary of the pain points. It is grounded in participant accounts, explains why each problem matters, and avoids turning every proposed feature into an interview finding. I would keep most of it.

## What works well

- The distinction between unanswered personal questions and explicit dissatisfaction with AI is useful. Including P5 is reasonable because the pain point is broader than poor AI responses.
- The conservative forgetting count and the separation of less-supported gaps are sensible. The document also correctly avoids repeating the findings document’s unsupported claim that negative emotions last two days on average.
- Privacy is described accurately as reluctance to disclose dreams to other people, without claiming that participants requested particular technical protections.

## What I would improve

**1. Separate forgetting from wanting to preserve a dream.** Four people describe memory loss, but that does not mean all four experience it as a problem worth solving. P3 does not value recording; P6 mainly wants to share selected interesting dreams. Keep the count, but describe it as the number reporting forgetting, not the number wanting a recording app. The strongest value proposition is helping people preserve dreams they care about.

**2. Make the ranking less dependent on participant counts.** Counting mentions is a reasonable way to organize this small sample, but one additional mention should not determine product priority. Explain that the ranking is provisional and also consider motivation and the cost of the problem. For example, an unanswered personal question may motivate app use more strongly than routinely forgetting an unimportant dream.

**3. Narrow the emotional-distress wording.** P1 and P3 show continuing emotional effects. P4 seeks relief from nightmares but also says dreams have little influence on daily life. This supports a need to make sense of unsettling dreams more clearly than a uniform problem of lasting distress. Supportive reflection is a plausible response; the interviews do not show that DreamLog will reduce fear.

**4. Preserve the difference between support and entertainment.** Unfriendly feedback is a clear problem for P1. P5’s brief responses suggest an unmet opportunity, but the notes do not clearly establish how dissatisfied they are. Meanwhile, enjoyable exchanges are already valuable to several participants. A short closing sentence should acknowledge creative enjoyment as a positive reason to use DreamLog, even though it is not a pain point.

Overall, E-A needs small adjustments to how it interprets frequency and motivation, rather than a rewrite. Its clearest opportunity is preserving personally meaningful dreams and enabling relevant, private reflection.

---

### E-B.md — Full Text

*Verbatim from `egm_docs/E-B.md`.*

# E-B: DreamLog Features and Desired User Value

The interviews suggest that users value preserving dreams, understanding themselves, receiving engaging and supportive responses, and keeping sensitive experiences private. Different features can deliver these benefits. DreamLog’s proposed advantage over separate memos, messages, and AI chats is bringing capture, personal context, and later reflection together; that continuity needs to prove useful in practice. The ranking below compares their expected importance and fit with those desires; **participants did not directly rank the features.**

## What participants want to gain

| Desired value | Interview examples | Features that could deliver it |
| --- | --- | --- |
| **Keep a personally meaningful dream before it disappears** | P3–P6 describe forgetting dreams or details; P2 prefers voice for expressing messy thoughts. | Voice capture, a dream journal, optional recall questions |
| **Understand the dream in relation to their own life** | P1 wants their concern understood; P2 rejects explanations that do not fit their experience; P4 and P5 seek insight into personal needs and thoughts. | Personal reflection, a pattern finder, discussion from different perspectives |
| **Feel heard and supported** | P1 receives unfriendly feedback; P5 processes emotions alone; P4 seeks reassurance after nightmares. | Personal reflection, a responsive private dream forum |
| **Explore sensitive dreams without unwanted disclosure** | P2 withholds private content; P4 uses AI to discuss private dreams. | Private reflection and a private AI forum, with user-controlled sharing |
| **Enjoy and express unusual experiences** | P1 enjoys sharing interesting dreams; P2 values imaginative responses; P5 treats dreams as stories or artwork; P6 enjoys sharing for fun. | Dream visuals, varied forum perspectives, selective sharing and community |
| **Revisit dreams and notice connections over time** | P2 sometimes returns to old dreams; P3 describes recurring nightmares; P5 uses chat history as a record. | A searchable journal and personal pattern finder |

These desires do not imply that everyone wants every feature. P3, for example, describes distress and rapid forgetting but does not value recording or sharing dreams.

## Features ranked by expected user value

| Rank | Feature | Main contribution | Strength of interview connection |
| --- | --- | --- | --- |
| 1 | **Voice dream capture** | Preserve fleeting details with little effort | Strong; includes an explicit voice preference |
| 2 | **Personal reflection conversation** | Address the user’s actual question with relevant personal context | Strong support for the desired outcome |
| 3 | **Private dream forum with AI personas** | Combine responsive discussion, varied perspectives, companionship, and privacy | Strong support for these needs; the format is inferred |
| 4 | **Personal pattern finder** | Connect dreams over time and support self-understanding | Meaningful support; demand for automated detection is inferred |
| 5 | **Searchable dream journal with summaries and tags** | Keep an accessible history for revisiting and reflection | Supported by recording behavior and interest in old dreams |
| 6 | **Dream image/video generation** | Turn unusual experiences into something vivid and creative | Indirect support from entertainment and artistic interests |
| 7 | **Optional recall questions** | Help users describe remaining fragments | A plausible response to incomplete recall; not directly requested |
| 8 | **Selective sharing and an optional real community** | Support connection, entertainment, and exchange with other people | Direct social interest, with differing privacy preferences |
| 9 | **Sleep-data integration** | Explore possible links between sleep and dream experiences | Limited direct support |

The order reflects problem importance, breadth of relevant needs, and how directly the feature could meet them. Close rankings are approximate, and strong support for a need does not validate a particular feature. This is not a build order: capture, a saved journal, and personal reflection form the clearest core experience. Features may work together, so the list should not be read as nine independent requirements.

## Feature evaluation

### 1. Voice dream capture

Users speak a dream description and receive editable text, with typing also available. They can save incomplete thoughts immediately and add details later.

This directly addresses DreamLog’s most time-sensitive problem. P4 forgets dreams after washing up, and P6 loses details while retelling them. P2 explicitly prefers voice because it lets messy thoughts flow naturally. Capture is important both on its own and because later discussion, visuals, and pattern analysis depend on having a record.

> “I would forget about details in the dream when I’m telling others.” — P6

### 2. Personal reflection conversation

A private one-to-one conversation helps the user explore a chosen question: what felt upsetting, what might connect to daily life, or what makes the dream interesting. Relevant life details and past dreams can inform the exchange when the user chooses to provide them.

P1’s dissatisfaction concerns misunderstanding their intent, while P2’s concerns explanations that do not fit their life. P4 seeks reassurance and P5 seeks self-understanding. A conversation can clarify the question before offering interpretations and let the user correct suggested connections. Its value depends on personal relevance and attentive responses, rather than simply providing more analysis. It should help users explore and question possible connections, without claiming to reveal a dream’s true meaning.

### 3. Private dream forum with AI personas

Each dream becomes a private post. Clearly identified AI personas respond from different viewpoints, ask questions, and continue the discussion when the user replies.

This offers another way to deliver the value of conversation. P2 enjoys imaginative responses, P1 receives unsupportive feedback, P5 describes limited replies, and P6 enjoys social exchanges. A forum could combine playful reactions, thoughtful reflection, and emotional support around the same dream, while allowing sensitive content to remain private. Compared with a single conversation, its potential advantage is the range of perspectives and opportunities for interaction.

The personas need to engage with the actual dream and the user’s concern. Generic comments such as “cool” would reproduce the limited responses participants already describe. The interviews support the underlying needs more strongly than the specific forum format; interest in a real community does not establish a preference for AI companions. Comparing a simple private conversation with the forum would help test whether multiple perspectives make users feel more understood or make the exchange more enjoyable.

### 4. Personal pattern finder

Identify recurring people, places, emotions, and themes across saved dreams. Show the related entries and help users explore possible connections to their life.

P2 wants to understand how dreams reflect real life, P5 wants insight into thoughts and needs, and P3 describes recurring nightmares. A pattern finder could make reflection cumulative: users can see whether a theme repeats, changes, or appears around particular experiences. This connects the proposal’s personal analysis with its persistent dream memory.

Its value would be greater if it helps compare experiences rather than merely count repeated words. Users should be able to question a pattern and correct mistaken links. Recurrence and self-understanding are supported; a preference for automatic pattern detection remains inferred. Its usefulness also depends on having enough saved dreams to make comparisons meaningful.

### 5. Searchable dream journal with summaries and tags

Keep dated dream entries, editable summaries, and suggested tags in a searchable history. Preserve the original description and allow edits and deletion.

P4 uses memos, P5 uses chat history, and P2 sometimes wants to revisit old dreams. A journal gives these behaviors a lasting home and supplies the history needed for the pattern finder and personal reflection. Summaries and tags can make revisiting easier, although participants did not explicitly identify manual organization as a major problem. A saved, revisitable record has value on its own. It receives less space here for brevity, but should be available before features that depend on a growing dream history.

### 6. Dream image/video generation

Create an adjustable visual interpretation of a dream, allowing users to explore scenes in a chosen style.

P5 regards dreams as stories or artwork, while P1 and P6 enjoy interesting or unusual dreams. Visuals could help users revisit the atmosphere of a dream, express something difficult to describe, or create something worth sharing. This gives the feature a connection to creative enjoyment beyond analysis alone.

No participant directly requests visual generation. Its value is therefore promising but less established than capture or personally relevant reflection. Generated scenes are imagined representations, rather than recovered memories. They can succeed through enjoyment and expression even if they do not improve interpretation.

### 7. Optional recall questions

After initial capture, ask brief questions about remembered settings, people, events, or feelings. Users can skip questions or say they do not remember.

P4 has uneven recall, and P6 loses details while speaking. Gentle prompts could help users describe what remains and produce richer material for reflection. However, this benefit is inferred. Questions should avoid inventing details or delaying the initial recording; the feature works best as an optional follow-up.

### 8. Selective sharing and an optional real community

Let users share a chosen entry or excerpt while keeping private context and analysis separate. An optional community could support viewing others’ dreams and discussing them.

P6 explicitly likes the idea of a dream-sharing community; P1 enjoys sharing interesting dreams, and P2 appreciates imaginative responses. This feature serves the desire for actual human connection, which an AI forum may not satisfy. It ranks lower as a shared priority because users differ in what they want to disclose, and real participants cannot guarantee timely or supportive replies. Private reflection should remain available without participation.

### 9. Sleep-data integration

Connect dream entries with user-authorized sleep records from another device and display possible trends.

This extends the proposal’s long-term exploration of sleep and dreams and may complement P4’s interest in understanding personal needs. It could add another perspective to the pattern finder, but no interviewee explicitly asks for sleep tracking or device integration. Its added value should be explored after the more clearly supported experiences. Associations between sleep records and dreams should be presented as possible relationships rather than causes.

## Sources

- **Findings Structure(1).docx:** interview summaries and findings.
- **ShuttleCode Proposal 2026.9.24.pdf:** value proposition.
- **feature explanation(2).txt** and **DreamLog Feature Design(2).docx:** proposed feature ideas.

---

### G-B.md — Full Text

*Verbatim from `egm_docs/G-B.md`.*

# G-B: Review of E-B

E-B is a strong connection between desired user value and possible features. It explains benefits in plain language, includes useful basic functionality, and clearly labels inferred demand. The proposed features are reasonable, but the ranking is more confident than the evidence supports in a few places.

## What works well

- Starting with desired value keeps the document focused on users rather than technology. Capture, personal relevance, privacy, support, and enjoyment all have credible connections to the supplied accounts.
- The AI forum section correctly distinguishes interest in human interaction from interest in AI personas. The warnings about generic replies and imagined visuals are useful product guidance.
- Sleep integration receives appropriately low priority. Recall questions are also sensibly optional and come after initial capture.

## What I would improve

**1. Treat the AI forum as a promising format to test.** Its underlying needs are supported, but ranking it third bundles several possible benefits into one feature. P2 explicitly likes safe, interactive one-to-one chat, and P6 wants a real community. Neither establishes a preference for several AI personas. Compare a simple private conversation with a persona forum and see which helps users feel understood or enjoy the exchange more. The forum can remain a leading concept without being presented as a validated priority.

**2. Give the journal more weight as a complete user experience.** A saved, revisitable record delivers value on its own. It also enables personal reflection and pattern finding. Calling it a foundation that needs less emphasis is fair for the document’s length, but should not imply lower implementation priority. A simple capture-and-history experience should come before automatic pattern detection, whose demand remains inferred and whose usefulness depends on having enough entries.

**3. Separate evidence strength from product priority.** The document already labels uncertainty well, but a numbered list can still suggest a precision the interviews do not provide. Grouping features into “core experience,” “promising extensions,” and “explore later” would be more useful for scoping. Capture, journal, and personal reflection are the clearest core; the forum, pattern finder, and visuals deserve focused validation.

**4. Explain why users would switch from current tools.** Participants already use memos, voice messages, friends, and general-purpose AI. DreamLog’s strongest proposed advantage is keeping capture, personal context, and later reflection together. More AI commentary alone may not be enough. State this advantage explicitly, and frame useful continuity as something to demonstrate rather than an automatic benefit of storing more data.

**5. Keep creative value distinct from claims about insight.** Images and playful discussion can succeed because users enjoy them, even if they do not improve interpretation. Likewise, personal reflection should help users explore and question connections rather than imply that the app can reveal the true meaning of a dream. This distinction matters given the more clinical language in the feature-design document.

Overall, the feature set is fine. The main improvement is a clearer core experience and a more provisional ranking of the ambitious features. A small prototype comparison and a short trial with saved dreams would help resolve these choices.

---

### E-C.md — Full Text

*Verbatim from `egm_docs/E-C.md`.*

# E-C: DreamLog Mobile App Design

## App concept

DreamLog is a private dream journal with embedded AI that helps users **capture → revisit → reflect → explore**. Users can save a fragment immediately, return for personally relevant discussion, explore different perspectives, and discover connections across their history. Creative features offer another reason to return, even when users do not want an interpretation.

The design follows E-A’s pain points, E-B’s desired benefits, and the three functional levels below. These are proposed software experiences, not claims that their benefits have already been demonstrated.

## Three functional levels

| Level | Features | Role in the app |
| --- | --- | --- |
| **Basic** | Create, read, update, and delete dream records | Preserve original accounts and give users control over their history |
| **Advanced** | Voice input, dream analysis, sleep-data integration | Make capture easier and support personally relevant reflection |
| **Novel** | Image/video generation, private AI dream forum, pattern finding | Enable creative exploration, varied interaction, and connections across dreams |

AI summaries, suggested tags, and optional recall questions belong to the advanced capture and analysis experience. Natural-language retrieval supports analysis and the novel pattern finder. Privacy, editing, and sharing controls apply across levels.

## Mobile navigation

Use four main tabs: **Journal, Forum, Patterns, Settings**, with a prominent **Record dream** action always available.

- **Journal:** dated entries, search, and filters. Opening an entry reveals its original description and actions for reflection, forum discussion, and visuals.
- **Forum:** private dream posts with clearly labeled AI replies and threaded conversations.
- **Patterns:** recurring themes and related dreams, with optional sleep comparisons.
- **Settings:** personal context, privacy, connected sleep sources, and conversation preferences.

Users can record and leave without completing a questionnaire or starting an AI interaction. The app should also work for someone who only wants to keep selected interesting dreams.

## Basic: A lasting dream record

### 1. Dream journal and record detail

A new record needs only a description; title, date, and optional mood can be added or changed. Journal cards show a short preview, date, and any accepted tags. Users can open, edit, or delete an entry at any time.

The detail screen separates **What I recorded** from AI summaries, reflections, conversations, and visuals. Users can add a newly remembered detail without losing the distinction between their account and generated material.

This delivers value on its own: a dream is saved and available to revisit. It also provides a shared record for every other feature, avoiding separate copies scattered across notes and conversations.

## Advanced: Easier capture and personal reflection

### 2. Voice capture with optional recall prompts

**Flow:** Tap Record dream → speak or type → save → optionally review the transcript or add details.

Save typed drafts as the user writes and retain a recoverable audio recording when voice capture ends. Transcription and AI processing should not block saving. If a service fails, keep the available recording or text and allow retrying later.

AI turns speech into editable text and suggests a concise summary and tags. After saving, **Help me remember** can ask a few open questions, such as “What do you remember about the setting?” Users can skip every question. Avoid supplying invented details as recall suggestions.

**Value:** Preserve fleeting, messy thoughts quickly, then make the record easier to revisit. Keep capture short enough for the first moments after waking.

### 3. Personal reflection conversation

From a record, users choose **Explore a question**, **Talk through a feeling**, or **Discuss for fun**, or simply type their own request. The first response should address that goal rather than automatically produce a long interpretation.

The AI uses the current dream, the ongoing conversation, and relevant history or personal context the user permits. It can ask a clarifying question when a connection depends on missing information. Responses offer possible readings and questions for reflection, with controls such as **This fits**, **That does not fit**, and **Add context**.

A small **Context used** view shows which past entries or life notes informed a response. Users can correct those notes or exclude an entry from future analysis. For unsettling dreams, a supportive response can acknowledge the feeling and offer a gentle conversation without insisting on interpretation.

**Value:** Address the user’s actual concern, support reassurance, and explore personal connections. The app helps users question meanings rather than claim to reveal a dream’s true meaning or guarantee reduced fear.

### 4. Sleep-data integration

Users can connect a supported sleep-data source with permission. Pair available sleep sessions with dream entries by date, allowing corrections when timing is ambiguous.

Show available measures, such as duration and timing, alongside recorded dream moods and themes. AI can describe possible associations using the displayed records. Missing data stays visible; the app should not infer that an unrecorded dream did not occur.

**Value:** Offer an additional way to explore experiences over time. This is an optional extension with weaker support in E-B, so capture and reflection remain useful without it. Sleep associations are exploratory, not causal explanations.

## Novel: Distinctive AI experiences

### 5. Private dream forum

**Flow:** Open a dream → choose Start discussion → select a question or discussion goal → receive AI replies → reply to a chosen persona.

The dream becomes a private post with its own comment threads. A small set of clearly identified AI personas can offer supportive, reflective, and imaginative perspectives. Users can request fewer voices, stop a thread, or continue privately with one persona.

Each reply should refer to a relevant dream detail or user question. Personas should contribute different angles, ask useful follow-up questions, and respond to corrections. They should not merely repeat praise or pretend to be real people. A persona can refer to an earlier discussion only when that context is allowed and relevant.

**Value:** Provide engaging responses, companionship, and varied perspectives while keeping sensitive content out of interpersonal discussion. The forum offers a playful route into reflection, while one-to-one analysis remains available for users who prefer it. Compare these formats to learn whether the forum improves enjoyment or feeling understood.

### 6. Personal pattern finder

The Patterns tab presents cards such as **Recurring settings**, **People who appear together**, and **Repeated emotions**. Each card shows the matching dreams, dates, and examples behind it. Tapping a card opens a side-by-side comparison and an optional reflection conversation.

AI groups similar descriptions rather than relying only on exact words. Users can separate mistaken matches, confirm that two descriptions refer to the same person, or reject a suggested theme. Plain-language search, such as “Find dreams about being late,” helps users revisit relevant entries.

When history is sparse, show related entries or say that there is not enough material to describe a recurring pattern. Any sleep comparison appears only when suitable data exists.

**Value:** Make personal history useful for revisiting dreams and exploring changes over time. The feature links capture with later reflection; it should demonstrate useful connections rather than assume that more stored data automatically creates insight.

### 7. Dream image/video studio

From a dream, users choose a scene, review its description, select a style, and generate an image or short video. They can adjust details and save chosen versions with the entry.

AI uses the user’s recorded description and approved additions. Label the result as a **creative interpretation**, keep the original account accessible, and avoid updating factual dream tags from generated details. Generation progress and retry controls allow users to leave the screen without losing the entry.

**Value:** Express unusual experiences, revisit an imagined atmosphere, and create something enjoyable to share. The experience can succeed through creativity without improving interpretation or reconstructing forgotten memories accurately.

## Privacy and selective sharing

Dreams, analysis, and AI forum posts are private by default. Explain that private AI interactions may still involve processing by the app’s AI services; an AI forum is not a public community.

A separate **Share** action previews exactly what will leave the app: a selected excerpt, visual, or user-approved summary. Personal context and private threads are excluded unless deliberately selected. This supports human connection without requiring a public feed. A real community is a possible later extension, distinct from the AI forum.

Deleting a dream should also remove its associated analysis, threads, and visuals from the app and exclude it from future retrieval and patterns. Previously exported copies remain outside the app’s control.

## Coverage of pain points and benefits

| Pain point or desired benefit | Design response |
| --- | --- |
| Dream details fade quickly | Immediate voice/text capture, saving before AI processing, optional recall prompts |
| Personal questions remain unanswered | Goal-led reflection, permitted life context, corrections and follow-up questions |
| Unsettling dreams prompt fear or a need for reassurance | Supportive conversation with a choice to explore feelings without forced interpretation |
| Responses feel limited or discourage sharing | Responsive one-to-one discussion and varied AI forum threads |
| Sensitive dreams are difficult to disclose | Private records and discussions, controlled context, selective sharing |
| Revisit dreams and notice connections | Journal history, search, related entries, inspectable pattern cards |
| Enjoy and express unusual experiences | Creative visuals, playful forum perspectives, shareable excerpts |
| Explore sleep–dream relationships | Optional sleep integration and clearly framed trend comparisons |

## Suggested build sequence

Start with CRUD, quick capture, and personal reflection as one complete experience. Add the private forum and image generation so users can explore both conversation and creative value. Develop pattern finding as saved history becomes available, then extend it with sleep data and video generation. These stages preserve all three levels while allowing each experience to be evaluated separately.

## Sources

- **E-A.md:** pain points and related gaps.
- **E-B.md:** desired benefits and feature priorities.
- **ShuttleCode Proposal:** Basic, Advanced, and Novel functional levels, as specified for this design.

---

### G-C.md — Full Text

*Verbatim from `egm_docs/G-C.md`.*

# Review of E-C: DreamLog Mobile App Design

## Overall assessment

E-C presents a coherent product concept with a clear progression from basic dream recording to AI-assisted reflection and more experimental experiences. The strongest part is that the design does not make AI mandatory: a user can simply record a dream and leave, while AI features are available when they want deeper reflection or creative exploration. The separation between the user's original record and AI-generated material is also a good product decision.

The main issue is that the document currently contains many individually reasonable features, but the product's central experience is somewhat diluted. It would benefit from a clearer statement of what users should primarily come back to DreamLog for, and from stronger prioritization among the advanced and novel features.

## Comments and suggestions

### 1. Make the core product loop more explicit

The document describes the app as **capture → revisit → reflect → explore**, which is a useful framing, but the later sections mostly describe features independently. It would be stronger to show how these features form a recurring user loop.

For example, a user might quickly record a dream in the morning, receive lightweight organization, later return to discuss it, and eventually discover connections with previous dreams. This would make pattern finding feel like the result of continued use rather than another separate feature.

The image/video studio and forum should also be positioned relative to this core loop. At the moment, they can feel like parallel experiences rather than parts of one product.

### 2. Prioritize the advanced features more aggressively

Voice capture and personal reflection appear much more central to the product than sleep-data integration. Sleep integration adds interesting information, but it introduces additional implementation work, permissions, data-quality issues, and interpretation risks while providing less obvious immediate value.

The suggested build sequence already delays sleep integration, which is sensible. I would go further and treat it as an optional later experiment rather than an equally important advanced feature.

### 3. The private AI forum needs a stronger reason to exist

The forum is distinctive, but it overlaps substantially with the personal reflection conversation. Both allow the user to discuss a dream with AI and receive different perspectives.

The document should define more clearly what the forum enables that a normal AI conversation cannot. The strongest possible distinction is probably **simultaneous contrasting perspectives**: several recognizable viewpoints responding to the same dream and to each other. If the experience is simply multiple independent chatbot personas, it may feel artificial or unnecessarily complicated.

It may also be worth testing whether users actually understand the word “Forum” as a private AI-only space. Many users will naturally assume that a forum contains other people.

### 4. Pattern finding may be the strongest long-term differentiator

The pattern finder connects directly to a major advantage DreamLog can have over a general chatbot or notes app: it accumulates structured personal history over time. Showing the evidence behind every pattern and letting users correct matches are particularly good decisions.

This feature could be integrated more deeply throughout the product. For example, a reflection conversation could surface a relevant previous dream when appropriate, and a dream detail page could show related entries without requiring the user to visit the Patterns tab. The dedicated Patterns view can still provide broader exploration.

### 5. Be careful about how much AI appears immediately after capture

The capture flow correctly emphasizes saving before AI processing. However, summaries, tags, recall questions, reflection, patterns, and creative generation create many possible actions immediately after recording.

The product should avoid turning a very lightweight activity into a dashboard of AI suggestions. Consider a simple default post-save state with one or two contextual actions, while keeping the rest available from the dream detail page.

### 6. Personal context needs a clearer product model

The reflection feature can use “personal context the user permits,” and Settings includes personal context, but it is not fully clear how users create or manage this information.

This matters because personal context could substantially improve reflection while also being sensitive. The design should specify whether context comes from explicit user notes, previous dreams, previous conversations, or inferred information. Explicitly saved context and automatically inferred context should probably be distinguishable and editable.

### 7. Image and video generation are appealing but should remain secondary

The creative studio is a reasonable novel feature and gives the product value beyond interpretation. The decision to label outputs as creative interpretations rather than reconstructions is especially important.

However, image generation is likely sufficient to test this value initially. Video generation adds cost, waiting time, and interface complexity without establishing a fundamentally different user need. It makes sense as a later extension only if users strongly engage with generated dream imagery.

### 8. Consider whether four permanent tabs are necessary

Journal is clearly central, and Patterns can justify its own destination once users have enough history. Forum is less obviously a permanent top-level tab because discussions originate from individual dreams.

A simpler navigation structure could keep Journal and Patterns prominent while making AI discussions accessible from each dream. If the forum eventually develops enough independent browsing or ongoing threads, it can then justify its own tab.

### 9. Privacy design is good, but deletion semantics may be technically demanding

Private-by-default behavior, selective sharing, and showing what context AI used are strong product choices. They fit the sensitivity of dream records and give users understandable controls.

The statement that deleting a dream removes it from associated analyses, threads, visuals, future retrieval, and patterns is also desirable, but the implementation needs to ensure that derived AI data and indexes can actually honor this behavior. This should be treated as a system requirement rather than only a UI feature.

### 10. Define success criteria for the major experiences

The document occasionally mentions evaluation, especially for the forum, but the product would benefit from simple success criteria for each major feature.

For example, quick capture could be evaluated by completion and abandonment; reflection by whether users continue the conversation or mark responses as fitting; patterns by whether users open the supporting dreams and confirm suggested relationships; and creative generation by whether users save, regenerate, or share results. These do not need to become formal metrics in this document, but they would make prioritization and future testing easier.

## Recommended product emphasis

The strongest version of DreamLog is not a collection of many AI dream features. It is a **personal dream history that becomes more useful over time**.

I would center the product around three connected experiences:

1. **Capture reliably and with very little friction.**
2. **Have personally relevant conversations about individual dreams.**
3. **Use accumulated history to rediscover dreams and notice meaningful connections.**

The AI forum and visual generation can then serve as optional, more playful ways of engaging with the same dream history. Sleep integration and video generation should be treated as later extensions until the core loop has demonstrated value.

Overall, E-C is a solid product direction. The next improvement should be less about adding functionality and more about establishing hierarchy: which experience is the reason to use DreamLog, which features strengthen that experience, and which are experiments around it.

---

### E-D.md — Full Text

*Verbatim from `egm_docs/E-D.md`.*

# E-D: DreamLog Final Feature Specification

## Product concept and user journey

DreamLog is a private mobile dream journal with embedded AI. Its central value is bringing **quick capture, personal context, and later reflection into one lasting dream history**. Users return both to understand experiences and to enjoy expressing unusual dreams.

The recurring journey is **capture → save → return → reflect or create → discover connections**:

1. In the morning, the user records a dream in a few words or by voice and saves it immediately.
2. The saved entry remains available as an original account, with lightweight AI organization.
3. Later, the user returns to ask a personal question, explore several perspectives in the private forum, or create a visual interpretation.
4. As entries accumulate, related dreams appear within individual records and conversations. The Patterns view provides a broader view of recurring experiences.
5. Users can revisit those connections, add context, and record future dreams within the same history.

Each step is optional. Saving a personally meaningful dream is a complete use of the app; users do not need to analyze every entry or build a recording habit to benefit.

## Final feature list and functional levels

| Level | Feature | Purpose |
| --- | --- | --- |
| **Basic** | 1. Dream journal and record management | Create, read, update, and delete dream records |
| **Advanced** | 2. Voice capture and lightweight organization | Preserve fleeting details and make records readable |
| **Advanced** | 3. Personal dream reflection | Explore the user’s question with relevant context and supportive responses |
| **Advanced** | 4. Sleep-data integration | Explore possible relationships between sleep and recorded dreams |
| **Novel** | 5. Private AI dream forum | Explore contrasting perspectives through an interactive private discussion |
| **Novel** | 6. Personal pattern finder | Find and inspect connections across dream history |
| **Novel** | 7. Dream image/video studio | Turn dream descriptions into creative visual experiences |

Privacy, context controls, and selective sharing support all seven features. Voice capture, the journal, and reflection form the core experience. The forum, patterns, and visuals deepen engagement with that same history. Sleep integration and video are included as secondary capabilities, without becoming prerequisites for the core experience.

## Mobile navigation

Use four tabs: **Journal, Forum, Patterns, Settings**, with a prominent **Record dream** action.

- **Journal** is the home screen. It contains dated entries, search, and filters. Dream detail is the common entry point for reflection, related dreams, forum discussion, and visuals.
- **Forum** collects the user’s private AI discussions so ongoing threads can be resumed across sessions. Its header says **Private AI discussions** to make the audience clear.
- **Patterns** shows recurring experiences across history and optional sleep comparisons.
- **Settings** contains personal context, privacy, conversation preferences, and connected sleep sources.

After saving, show a simple confirmation with **Done** and **Add details**. Summaries and tags can finish in the background. Reflection, forum discussion, and generation remain on the dream detail screen, avoiding a crowded set of AI suggestions immediately after capture.

## Basic: Preserve the user’s account

### 1. Dream journal and record management

Users create an entry from text or a saved recording. A title, date, and mood are optional and editable. Journal cards show a short preview, date, and accepted tags. Users can open, update, and delete records.

The detail screen keeps **What I recorded** separate from AI summaries, analysis, forum replies, and visuals. Users can add remembered details or correct transcripts. AI-generated content never silently replaces their account.

Every feature attaches to the same dream record. Editing an account marks affected AI outputs as based on an earlier version and allows regeneration; summaries and pattern links are refreshed from the updated account.

**Why this belongs:** A saved, revisitable record has value on its own. It also gives later reflection and creative work a consistent source, rather than requiring users to copy information between separate tools.

## Advanced: Capture easily and reflect personally

### 2. Voice capture and lightweight organization

**Flow:** Record dream → speak or type → save → optionally review or add details.

Save typed drafts as the user writes. Retain a recoverable audio recording when voice capture ends; transcription and analysis do not block saving. If processing fails, preserve the available text or audio and offer a retry. Users can remove audio after reviewing the transcript.

AI produces an editable transcript, a concise summary, and suggested tags for people, places, emotions, and themes. The original remains available. **Help me remember**, opened from Add details, asks a few optional, open questions about what the user still recalls. It accepts “I don’t remember” and does not introduce invented details.

**Why this belongs:** Dream details can disappear during morning routines or retelling. Quick capture preserves fragments first; organization and prompts help users return to them later without lengthening the initial task.

### 3. Personal dream reflection

From an entry, users select **Explore a question**, **Talk through a feeling**, or **Discuss for fun**, or write their own request. The AI addresses that goal and asks for clarification when needed. It offers possible connections and questions rather than a fixed interpretation.

The conversation uses the current dream and thread by default. Users can allow relevant past dreams and saved life context. A **Context used** view identifies the entries and notes informing a response. Controls such as **This fits**, **That does not fit**, and **Add context** let users guide the discussion.

**Personal context model:** Users can write and edit life notes, such as a recent event or an important relationship. When a conversation suggests something worth remembering, the app asks whether to save it. Suggested notes remain separate from confirmed notes until accepted. Users can exclude individual dreams from AI use and disable historical context for a conversation. AI guesses are not silently saved as personal facts.

Relevant previous dreams can appear as small linked cards within reflection. Users can open them, compare experiences, or dismiss the connection. For unsettling dreams, the response acknowledges feelings and offers a gentle exchange without requiring analysis.

**Why this belongs:** Personal questions need responses that understand the user’s concern and context. Reflection should help users explore and question connections, not promise a true meaning or a reduction in fear.

### 4. Sleep-data integration

Users can connect a supported sleep-data source with permission. The app displays available sleep duration and timing alongside dream entries, pairing sessions by date and allowing corrections.

Within Patterns, users can compare sleep measures with recorded moods or themes. AI describes possible associations using the displayed records and identifies missing information. An absent entry is not treated as evidence that no dream occurred. Disconnecting a source stops new imports and lets users remove imported data.

**Why this belongs:** Sleep information adds another angle to long-term exploration. Its value is less established than capture and reflection, so it stays optional. Displayed relationships are exploratory associations, not explanations of what caused a dream.

## Novel: Explore the same history in distinctive ways

### 5. Private AI dream forum

**Flow:** Open a dream → Start discussion → choose a question or goal → receive several perspectives → reply and continue a thread.

A dream becomes a private post. A small set of clearly labeled AI personas offers supportive, reflective, or imaginative viewpoints. Unlike one-to-one reflection, the forum presents contrasting responses to the same question together. Users can compare them, ask a persona to respond to another viewpoint, or continue with one voice.

Each contribution refers to dream details or the user’s question. Personas ask useful follow-up questions and respond to corrections; their roles should produce distinct perspectives rather than repeated praise. They can disagree gently without presenting their interpretations as facts. Users can reduce the number of voices, stop a thread, and resume past discussions from the Forum tab.

The forum shares the same permitted context as reflection. Personas are always identified as AI, and posting does not expose the dream to other users.

**Why this belongs:** This combines varied perspectives, engaging responses, companionship, and privacy. It also provides a playful experience for users who do not want a formal analysis. One-to-one reflection remains available for those who prefer a focused exchange.

### 6. Personal pattern finder

Patterns cards show recurring settings, people, emotions, and themes, with matching dreams, dates, and supporting excerpts. Opening a card provides a side-by-side comparison and an option to discuss it.

AI groups similar descriptions across entries, rather than only matching words. Users can confirm or separate matches, identify the same person across records, and reject suggested themes. Natural-language search, such as “Find dreams about being late,” provides another way to retrieve relevant history.

Related entries also appear on dream detail pages and in reflection when appropriate. The Patterns tab offers the broader overview. With sparse history, show related records or explain that there is not enough material to establish recurrence. Sleep comparisons appear only when suitable data is available.

**Why this belongs:** Continued recording can make earlier dreams useful again. Inspectable connections support revisiting and self-understanding without treating every repeated detail as psychologically meaningful.

### 7. Dream image/video studio

Users choose a scene from a dream, review its description, select a style, and generate an image or short video. They can adjust details and save selected versions with the record.

AI uses the recorded account and user-approved additions. Results are labeled **Creative interpretation**. Generated details stay separate from the original and do not become factual dream tags or evidence for patterns. Progress, cancellation, and retry controls let users leave and return without losing the entry.

Images provide the simplest creative experience; short video extends it for users who want movement or a sequence of scenes. Both belong to the final feature set, with image generation implemented first.

**Why this belongs:** Dreams can be enjoyable stories and unusual visual experiences. This feature supports expression, imaginative revisiting, and sharing, even when it contributes no new interpretation. It does not recover forgotten memories accurately.

## Privacy, sharing, and data consistency

Dreams, life notes, reflections, forum posts, and visuals are private by default. Explain that AI features may send permitted content to the app’s processing services; privacy from other users does not imply entirely on-device processing.

**Share** previews the exact excerpt, summary, or visual being exported. Personal context and private threads are excluded unless deliberately selected. This supports human connection without requiring a public feed. A real community is outside this final feature set.

Deleting a record removes its associated outputs from the app, excludes it from retrieval, and refreshes affected patterns. The same rule applies to stored search representations and pending generation work: a late result must not restore deleted content. Removed personal notes stop being used as context, and affected saved outputs can be deleted or regenerated. Previously exported copies remain outside the app’s control. These are system requirements as well as visible user controls.

## Coverage and indicators of value

| User need or benefit | Feature response | What to check |
| --- | --- | --- |
| Preserve meaningful dreams before details fade | Quick text/voice capture and journal | Users can finish saving without waiting for AI and retrieve their record later |
| Obtain personally relevant responses | Goal-led reflection and controlled context | Users report that responses address their questions; corrections affect follow-up replies |
| Seek support after unsettling dreams | Gentle reflection and supportive forum perspectives | Users find the exchange attentive and appropriate |
| Receive engaging, varied responses | Interactive forum threads | Users value comparing perspectives or continuing a discussion |
| Discuss sensitive dreams privately | Private records, explicit context controls, selective sharing | Users understand who can access a post and what will be shared |
| Revisit dreams and explore connections | Search, related records, pattern cards | Users open supporting entries and confirm or correct useful matches |
| Enjoy creative expression | Visual studio and playful discussions | Users save, revise, or share results and describe them as enjoyable |
| Explore sleep–dream associations | Optional sleep integration | Users can inspect the underlying records and understand the limits of suggested trends |

## Delivery sequence

Build a complete capture, journal, and reflection experience first. Add the forum and image studio around existing records, then deepen continuity through related-entry retrieval and pattern finding. Extend the experience with sleep integration and short video. The final feature set spans all three levels; this sequence reflects dependencies and keeps the central journey usable throughout development.

## Sources

- **E-C:** underlying mobile app design.
- **E-A and E-B:** pain points and desired value.
- **G-C:** selected clarifications on the user journey, context, feature distinctions, and evaluation.

---

## Earlier G-D and G-E Review Files

These originals describe the prior A/B/F scope and prior stretch-goal pairings. They are preserved as source documents, not represented as reviews of the current C/B/A scope.

### G-D.md — Earlier Full Text

*Verbatim from `egm_docs/G-D.md`; this file does not match the scope summarized in the current `EGMScoping.md`.*

# G-D: Review of Pivotal Node Classifications

Reviewed materials: E-E.md, E-D.md, and E-C(1).md. This review covers E-E’s top three base scopes: A, B, and F. E-D supplies the more explicit behavioral requirements.

## Overall assessment

The three arcs deliver DreamLog’s value proposition and are reasonable Story Arcs. Most proposed nodes can qualify as Rigorous Features under the supplied definition. Microphone capture and API integrations qualify through external dependencies; they do not need unusually complicated algorithms to count.

However, E-E lists feature sets, scores, and counts without an architecture graph or a completion condition for each arc. It therefore does not establish that every listed node is pivotal. A component can be rigorous without being necessary for the stated journey. Also, being required for a workflow does not automatically demonstrate a graph-theoretic articulation point: that claim needs a defined graph, including alternatives and edge direction. Use the practical “removing this prevents completion” test now, and provide the graph if the formal claim matters.

The target of five features should be a capacity constraint, not a reason to split ordinary storage into architectural nodes.

## Arc A: Record a Dream by Voice and Revisit Its Organized Account

| Proposed node | Rigorous Feature verdict | Pivotal verdict |
| --- | --- | --- |
| `microphone_audio_capture` | Yes: microphone hardware integration, permission handling, and recording lifecycle. | Yes for a voice-specific journey. Text input completes a different capture variant. |
| `speech_to_text_api` | Yes: an external transcription dependency. | Yes if completion includes a readable transcript; not required merely to save and replay audio. |
| `recoverable_audio_and_transcription_jobs` | Yes if it preserves job state across restarts, retries failures, and prevents duplicate or obsolete results. | Yes for the specified leave-and-return recovery behavior; not inherently required for a one-session success path. |
| `ai_summary_and_tag_extraction` | Yes: AI inference and structured output processing. | Yes if an organized account explicitly includes AI summary/tags. E-D also permits successful capture before these finish. |
| `dream_source_and_output_version_tracking` | Conditional: storing a version number or an output foreign key alone is ordinary CRUD. Dependency tracking, stale-output detection, and safe regeneration qualify. | Required for the edit-and-regenerate variant; not proven pivotal for initial recording and revisiting. |

**Suggested improvement:** Define completion as “audio is saved immediately; after processing, the user can return to a transcript and organized output; failures remain retryable.” Treat durable saving as an earlier successful milestone. Document version tracking as shared consistency infrastructure rather than assuming it is pivotal to every capture journey.

**Missing or underspecified dependencies:** Name the transcription provider and the AI provider, including whether they are separate services. Specify durable audio storage and the persistent processing mechanism that continues or resumes work after the app closes. These can belong inside existing nodes rather than inflate the feature count. Results must attach to the correct source revision, and deleting a recording or dream must prevent pending work from restoring it.

## Arc B: Explore a Personal Question Using Dream and Life History

| Proposed node | Rigorous Feature verdict | Pivotal verdict |
| --- | --- | --- |
| `dream_and_personal_context_retrieval` | Yes if it selects relevant material across records and notes, using semantic retrieval or meaningful relational joins. Reading one selected record alone is CRUD. | Yes for a journey explicitly using dream and life history. |
| `context_permission_filtering` | Yes if permissions govern retrieval, model inputs, retained context, and subsequent turns. A stored toggle alone is CRUD. | Yes for reflection using permitted personal history. |
| `ai_reflection_api` | Yes: an external inference dependency. | Yes for AI-generated reflection. |
| `response_source_linking` | Conditional: provenance connecting responses to the actual retrieved records, revisions, and excerpts qualifies; displaying clickable IDs alone does not. | Yes if inspectable “Context used” evidence is part of completion; otherwise it supports the answer rather than enables it. |
| `persistent_conversation_context` | Conditional: restoring permitted context, incorporating corrections, and managing context limits across sessions qualifies. Merely saving/loading messages is CRUD. | Yes for resuming a conversation across sessions; not necessary for one question and answer. |

**Suggested improvement:** State whether this is a single exchange or a resumed conversation. If all five nodes are intended to be pivotal, make completion include a resumed follow-up with inspectable, permitted sources. Record the exact context supplied to the model; do not rely on the model to invent valid source references. “Context used” should distinguish supplied sources from claims demonstrably supported by those sources.

**Missing or underspecified dependencies:** Explain how life notes become confirmed context, how corrections influence future replies, and how removed permissions affect retained conversation context. Filtering must happen before content reaches an external model, including content carried forward in thread history or summaries. Name the reflection provider and the retrieval method; embeddings or a vector service are dependencies only if that implementation is chosen. Source revision tracking is also relevant here but absent from B’s feature set, despite E-D’s requirement to mark affected AI outputs after edits.

## Arc F: Discover a Recurring Pattern and Inspect Its Supporting Dreams

| Proposed node | Rigorous Feature verdict | Pivotal verdict |
| --- | --- | --- |
| `persistent_entity_and_theme_grouping` | Yes: maintains cross-entry identities and accepted/rejected matches across sessions. | Yes for stable, user-correctable recurring groups. |
| `semantic_dream_matching` | Yes: transforms descriptions into semantic matches rather than exact-word lookup. | Required if this is how groups receive candidates; potentially overlapping if the grouping component already performs that work. |
| `pattern_aggregation_and_source_linking` | Yes if it computes recurrence and maintains supporting dreams/excerpts through corrections and updates. Static cards and links alone are insufficient. | Yes for discovering and inspecting an evidenced pattern. |
| `ai_summary_and_tag_extraction` | Yes as an AI integration. | Conditional: pivotal if matching/grouping consumes its extracted entities and themes. Summaries are not necessarily required if raw accounts are processed directly. |
| `dream_source_and_output_version_tracking` | Yes when it invalidates and refreshes derived matches and groups after source changes. | Required for trustworthy patterns across edits/deletions; its role needs explicit dependency edges. |

**Suggested improvement:** Specify one concrete pipeline, such as source account → extracted entities/themes → semantic candidates → persistent groups → pattern evidence. Give matching and grouping separate responsibilities if counting them separately: matching proposes similarities; grouping maintains identities and user corrections. Explain whether aggregation is a distinct component or part of grouping. The current names permit double counting.

**Missing or underspecified dependencies:** F needs eligibility filtering for dreams excluded from AI use. Persist user-confirmed merges, splits, and rejected themes so recomputation does not silently undo them. Define the minimum evidence for recurrence and how edits/deletions refresh counts and excerpts. Identify the model or matching method and any derived index; generated visual details must remain excluded from factual pattern evidence, as E-D requires.

## Scope and capacity recommendations

E-E’s five-node counts are plausible working estimates, not yet validated architectural counts. Document each node’s inputs, outputs, persistent state or external dependency, and the completion step that fails without it. Keep ordinary dream/note/message CRUD as supporting infrastructure outside the Rigorous Feature count.

Several requirements are already present in E-D but missing from E-E’s dependency accounting: privacy eligibility in F, source consistency in B, and lifecycle handling across all three arcs. Assign them to explicit shared components or existing node contracts. Do not automatically add a new node for each requirement.

Finally, qualify stretch costs as **net-new architectural nodes**, not implementation effort. Natural-language search still needs query handling and ranking; C and E need behavior and permission testing even if B supplies their architecture. “Zero new nodes” can be accurate without meaning “no additional work.” Recalculate scope costs after resolving the conditional classifications and overlapping responsibilities above.

---

### G-E.md — Earlier Full Text

*Verbatim from `egm_docs/G-E.md`; this file does not match the scope summarized in the current `EGMScoping.md`.*

# G-E: Architectural Leverage and State-Management Review

## Overall assessment

The expansions generally make sensible use of shared architecture. E-F offers relatively focused additions, while E-G ranges from a small extension of existing controls to a substantial expansion of the data lifecycle. The main weakness is treating node overlap as evidence that an expansion is effectively free. **Zero net-new nodes means component reuse, not zero implementation effort or zero failure risk.**

This review uses E-C(1).md only as design context and evaluates the six base-to-stretch pairings in E-F and E-G. These documents name components but do not define their state contracts, so the risks below are plausible failure paths, not confirmed implementation defects. Treat the three bases as alternative scope choices; do not assume each contains every feature described in E-C.

## Stretch Goal 1 — E-F

### Base A → C: Supportive follow-up after voice capture

**Leverage: reasonable, with a new stateful subsystem.** The saved dream and organized account provide a useful starting point for reflection. Adding persistent conversation context and an AI reflection API is a credible component-level description, but conversation persistence includes pending turns, failed responses, retries, and resumption—not just storing messages.

**Cascading risk:** A shared processing chain could make a reflection failure prevent a transcript or summary from becoming available. A late response could also attach to a dream that has since been edited or deleted. Automatic retries could create duplicate assistant turns or resume the wrong conversation.

**Suggestion:** Start reflection as a separate job after the dream is durably saved. Give each conversation and requested turn a stable identity, associate generated replies with the dream version used, and make retries safe to repeat. Reflection failure should leave capture and transcript access usable. State whether C uses only the selected dream and its conversation; adding permitted history would require capabilities beyond the two listed nodes.

### Base B → C: Supportive follow-up on the reflection base

**Leverage: strong.** Goal-led reflection already has most of the required conversation, context, and resumption machinery. A supportive mode is a natural extension.

**Cascading risk:** If the implementation stores the active goal or conversation memory globally, switching into supportive discussion could change an existing personal-question thread. A resumed thread might use the wrong goal or newly disallowed context.

**Suggestion:** Store the discussion goal and context choices per conversation, and recheck permissions when building each new response. Define whether supportive follow-up continues an existing thread or creates a separate one. The zero-node claim is reasonable if these behaviors are already supported; it still needs mode-specific response design and validation.

### Base F → G: Natural-language retrieval on the pattern base

**Leverage: the strongest pairing.** Semantic retrieval and links to source dreams can serve both pattern discovery and finding an old dream.

**Cascading risk:** If search writes query-specific groupings into the saved pattern state, temporary results could overwrite accepted patterns or corrections. A stale index could return deleted, excluded, or outdated dream content.

**Suggestion:** Keep search results separate from saved pattern decisions. Resolve results against current source records and applicable permissions before displaying them. Search should reuse retrieval without requiring pattern recomputation to succeed. Confirm that user corrections affect matching where appropriate without turning every search into a permanent pattern edit.

## Stretch Goal 2 — E-G

### Base A → B: Reflection using permitted history

**Leverage: useful, but this is the largest expansion of state-management responsibilities.** Assuming SG1 is complete, the four listed nodes extend its conversation and reflection infrastructure. Make that dependency explicit: without SG1, the two conversation/reflection nodes are also needed.

**Cascading risk:** Editing one dream or revoking access to a life note can affect retrieval, summaries, response citations, and future conversation context. If these derived states update inconsistently, the app may show corrected source text while continuing to reason from an old summary. A permission-filter failure could expose excluded context; a retrieval outage could block ordinary capture if the workflows are tightly coupled.

**Suggestion:** Establish source identity, revision tracking, and access rules before connecting history retrieval to conversations. Each generated response should record which source revisions it used. Recheck permissions before sending context to the AI and before accepting a delayed result. Mark affected outputs as outdated or unavailable as appropriate; do not silently treat them as current. Keep capture independent, and allow current-dream reflection when history retrieval is unavailable and the user has permitted that narrower context.

### Base B → E: Sensitive reflection with controlled history

**Leverage: strong, but conditional.** Zero new nodes is defensible if Base B already enforces context restrictions across retrieval, conversation memory, and resumed sessions. Private presentation alone does not establish this.

**Cascading risk:** An excluded dream could remain in a cached conversation summary or earlier assistant message and be reused indirectly. If a restrictive context choice is stored globally, a sensitive thread could also unexpectedly change the behavior of unrelated threads.

**Suggestion:** Give each conversation explicit context settings, bounded by the user's current permissions. Define what happens to existing replies and conversation summaries after a source is excluded or deleted. New responses must not reuse disallowed information through cached memory. Make the context settings visible when a sensitive conversation resumes. If Base B lacks these guarantees, describe E as requiring hardening of existing nodes rather than implying no additional work.

### Base F → A: Voice capture feeding pattern discovery

**Leverage: moderate.** Existing summary/tag extraction can organize transcripts, but microphone capture, recoverable jobs, and speech-to-text introduce a distinct asynchronous input lifecycle.

**Cascading risk:** A retried transcription might create a second dream or overwrite a user-corrected transcript. Partial transcripts and repeated tag updates could trigger inconsistent pattern results. A delayed job could recreate derived data after the dream was deleted. Shared processing capacity could let slow transcription jobs delay pattern retrieval.

**Suggestion:** Use one stable dream identity through capture and transcription, track job status separately, and retain recoverable audio on failure. Accept job results only when the source still exists and the expected revision is current. Define when a transcript becomes eligible for pattern indexing; avoid indexing every partial update. Separate transcription scheduling from interactive retrieval so an external service outage does not disable the existing pattern workflow.

## Recommended improvements to both exhibits

Keep the node counts, but add a short contract for each expansion: reused components, new persistent state, prerequisites, behavior after edit/delete/permission changes, and what remains usable when the extension fails. Replace “100% architectural overlap” with “no new component types; additional behavior and validation required” unless the full contracts already match.

Before accepting an expansion, verify a few consequential cases: an AI response arriving after an edit or deletion; a retry after interruption; a permission change before conversation resumption; and an external API outage while the base workflow is in use. These checks would make the leverage claims much more credible without requiring a large redesign.

**Recommendation:** Proceed with SG1 as scoped, subject to the boundaries above. For SG2, treat A → B as a substantial architectural extension, B → E as a permissions-and-memory hardening exercise, and F → A as a separately recoverable capture pipeline. Shared components provide leverage only when extension failures and stale state cannot compromise the base journey.
