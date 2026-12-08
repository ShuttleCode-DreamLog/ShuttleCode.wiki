# Code Review

Module ownership follows the team’s [Trello feature assignments](https://trello.com/b/cxQWQ9NF/shuttlecode), checked against the team-provided export on 8 December 2026, mapped to the current codebase. Each primary owner prepares to locate, explain, justify and modify their modules, including their failure paths and tests. The existing backup assignments are retained in the table below, with one backup role per member.

## Primary owners and backup speakers

Each Trello card links to the exact lines of code on `main` that implement it; the full board is [ShuttleCode on Trello](https://trello.com/b/cxQWQ9NF/shuttlecode). Ownership is for review coverage; it does not assert sole authorship of a shared implementation.

| Primary owner | Current modules | Trello cards (Skeletal Product Completed) | Backup speaker |
| --- | --- | --- | --- |
| Liangzhao Chen | Dream capture/edit state, durable drafts, queued resend and revision-aware saves | [Type and save a dream](https://trello.com/c/8pXpCKfY), [Sync queued dreams when the connection returns](https://trello.com/c/KcGb280v) | Danqi Hu |
| Danqi Hu | AI adapters, saved tasks, discussion streaming, pattern grouping/corrections and tag library | [Generate an AI summary and tags for a dream](https://trello.com/c/isL2qYBp), [Recurring patterns with counts and evidence](https://trello.com/c/CRNQT8kA), [Rename a pattern](https://trello.com/c/DKUsAZMh), [Split a pattern](https://trello.com/c/SHV1aOHU), [Dismiss a pattern](https://trello.com/c/5QlcxvsX) | Yushan Wei |
| Yushan Wei | Analysis/context, life notes/photos, Profile and related AI source controls | [Add a dated life note](https://trello.com/c/dAE6Cxjt), [Automatic dream analysis with its sources](https://trello.com/c/ReBqe5jU), [Include life notes in a dream's analysis](https://trello.com/c/8inxSMm5), [Exclude a dream or note from AI use](https://trello.com/c/cRlC2DIQ) | Zhe Nie |
| Zhe Nie | Launch, identity, privacy/settings/deletion, API transport, database/runtime and deployment | [Start the server](https://trello.com/c/BkcZve2Y), [Set up the journal on first launch](https://trello.com/c/1MSy5lEA), [Open settings](https://trello.com/c/QzqGEDSv) | Zimo Zhu |
| Zimo Zhu | Journal browsing/filtering, dream detail UI, home/garden rendering, shell and shared presentation | [Browse the dream journal](https://trello.com/c/et7zFmjp), [Reopen a saved dream](https://trello.com/c/pRtu3ptB), [Edit a saved dream](https://trello.com/c/anQRPZmV), [Filter the journal by date or tag](https://trello.com/c/s4XhRMCF), [Delete a dream with confirmation](https://trello.com/c/0xTW6p9d) | Liangzhao Chen |

## MVP ownership and review paths

The MVP cards add the following review paths to the Skeletal coverage above. Each path includes its shared transport, permission checks and failure handling; the table identifies feature ownership rather than exclusive authorship of every referenced file.

| Primary owner | Completed MVP cards | Implementation to explain |
| --- | --- | --- |
| Liangzhao Chen | [Keep an image version](https://trello.com/c/aqjjRATy) | `Visuals.swift`, `visuals.py`, `dream_visuals`: retain generated results across navigation/restart and tie each result to its scene and source revision |
| Danqi Hu | [Ask a follow-up question](https://trello.com/c/D1DFZvaM), [Save a fact from a discussion](https://trello.com/c/g55LHLmR) | `Discussion.swift`, `discussion.py`, `streams.py`: streamed replies, persisted context, and explicit handoff to editors |
| Yushan Wei | [Natural-language search](https://trello.com/c/M4AE2z4c), [Voice and editable transcript](https://trello.com/c/J6AVELYH) | `JournalModel.swift`, `dreams.py`, `Dictation.swift`, `DreamEditor.swift`: ranked retrieval and on-device speech feeding the ordinary text-save path |
| Zhe Nie | [Include similar earlier dreams](https://trello.com/c/qHX6xdEg), [Generate a scene image](https://trello.com/c/ODiiIOcr) | `analysis.py`, `visuals.py`, `providers.py`, `tasks.py`: eligible historical retrieval, citations, image dispatch and revision/permission checks |
| Zimo Zhu | [Set dream preview](https://trello.com/c/5APZrO7x), [Delete image version](https://trello.com/c/sgTbynbH) | `Visuals.swift`, `JournalView.swift`, `visuals.py`: selecting a saved preview without generation, authenticated loading and image deletion |

Source links for these modules and the surrounding data flow are in [[Project Architecture and Features]] and [[View UI/UX|View-UI-UX]].

## Tests, configuration and supporting files

| Owner | Review coverage |
| --- | --- |
| Liangzhao Chen | [backend/tests/test_journal.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/backend/tests/test_journal.py), [test_concurrency.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/backend/tests/test_concurrency.py); [ios/DreamLogTests/JournalTests.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/ios/DreamLogTests/JournalTests.swift); [ios/DreamLogUITests/EditorTests.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/ios/DreamLogUITests/EditorTests.swift) |
| Danqi Hu | Backend task, organize, corrections, discussion, patterns and tag-library tests; [ios/DreamLogTests/DiscussionTests.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/ios/DreamLogTests/DiscussionTests.swift), [SkeletalTests.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/ios/DreamLogTests/SkeletalTests.swift); [ios/DreamLogUITests/TagLibraryTests.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/ios/DreamLogUITests/TagLibraryTests.swift) |
| Yushan Wei | Backend analysis, permissions, notes/profile and photo tests; [ios/DreamLogTests/NotesProfileTests.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/ios/DreamLogTests/NotesProfileTests.swift) |
| Zhe Nie | Backend foundation and HTTPS smoke tests; [ios/DreamLogTests/FoundationTests.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/ios/DreamLogTests/FoundationTests.swift), [HTTPSIntegrationTests.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/ios/DreamLogTests/HTTPSIntegrationTests.swift); `backend/deploy/`, Python runtime/package/lock configuration, `scripts/run-local.sh`, [scripts/seed-local.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/scripts/seed-local.py), Xcode project/schemes and `ios/Configuration/`; repository tooling and development configuration |
| Zimo Zhu | [ios/DreamLogUITests/ScreensTests.swift](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/ios/DreamLogUITests/ScreensTests.swift), app assets, sample fixtures, HTML prototype/flow-map artifacts and shared UI presentation resources |

Documentation belongs to the owner of its corresponding feature; Zhe Nie coordinates architecture, setup and coding-instruction consistency, and Zimo Zhu coordinates UIUX presentation. Shared functions have the primary owner of their containing file; feature owners also prepare the call paths through them. This assigns the organization code in [dreams.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/backend/dreams.py) to Liangzhao's file coverage, with Danqi preparing the AI processing path, and journal search to that same file with Yushan preparing semantic retrieval.

## Review paths

- **Liangzhao:** typing → local draft → stable-ID save → revision conflict/reconciliation → queued resend.
- **Danqi:** save → eligible task → provider call → revision-safe result; discussion SSE; pattern evidence → rename/dismiss/split.
- **Yushan:** context eligibility → source selection → analysis; note save/photos/search → dependent output changes; Profile separation.
- **Zhe:** Keychain → privacy gate → Bearer resolution → owner-scoped request; startup/migration; delete server journal → local cleanup/recovery.
- **Zimo:** Home/tab navigation → journal filter/detail → editor/source/discussion navigation; empty/error states; folding and section order.

Voice input (`Dictation.swift`), generated images (`Visuals.swift`, `visuals.py`) and preview selection are present in the inspected December source. Final contribution descriptions follow the Trello assignments in [[Team Roster]]; the table above preserves the existing Skeletal review coverage. The backup table remains editable as the team finalizes its review schedule.
