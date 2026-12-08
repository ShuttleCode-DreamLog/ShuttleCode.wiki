# Team Roster

ShuttleCode builds DreamLog as a shared native iOS and Python backend project. The contribution descriptions below follow the team’s Trello feature ownership, with linked cards providing the task context. All 19 Skeletal and nine MVP feature assignments were checked against the team-provided Trello export on 8 December 2026. Shared infrastructure and reviews cross feature boundaries; ownership does not imply sole authorship. [[Code Review]] records module coverage and backup speakers, while [[Project Architecture and Features]] explains the resulting implementation.

## Liangzhao Chen — leonzc

Liangzhao’s contribution centers on reliable dream capture and saving. Liangzhao’s assigned [Type and save a dream](https://trello.com/c/8pXpCKfY) and [Sync queued dreams when the connection returns](https://trello.com/c/KcGb280v) features connect the editor to durable local drafts and server persistence. This responsibility covers preserving input across interrupted saves, reconciling revisions and retrying queued entries, so capturing a dream remains useful before the server or AI has completed its work. The MVP [Keep an image version](https://trello.com/c/aqjjRATy) card extends this persistence responsibility to generated images that users can revisit.

## Danqi Hu — danqihu

Danqi’s contribution centers on organizing dream content and making recurring patterns inspectable and correctable. Danqi’s assigned [AI summary and tags](https://trello.com/c/isL2qYBp) and [Recurring patterns with counts and evidence](https://trello.com/c/CRNQT8kA) features connect generated descriptions to supporting records. The [Rename](https://trello.com/c/DKUsAZMh), [Split](https://trello.com/c/SHV1aOHU) and [Dismiss](https://trello.com/c/5QlcxvsX) cards give users control over those groupings rather than requiring them to accept AI organization unchanged. The MVP [follow-up discussion](https://trello.com/c/D1DFZvaM) and [save discussion content](https://trello.com/c/g55LHLmR) cards extend reflection into a conversation with deliberate handoff to the dream or life-note editor.

## Yushan Wei — yushanwe

Yushan’s contribution centers on relating dreams to permitted life context. Yushan’s assigned [Add a dated life note](https://trello.com/c/dAE6Cxjt), [Automatic dream analysis with its sources](https://trello.com/c/ReBqe5jU) and [Include life notes in analysis](https://trello.com/c/8inxSMm5) features connect personal records to explanations whose inputs can be inspected. The [Exclude a dream or note from AI use](https://trello.com/c/cRlC2DIQ) card adds control over what analysis may use. The MVP [natural-language search](https://trello.com/c/M4AE2z4c) and [voice/transcript](https://trello.com/c/J6AVELYH) cards support finding dreams by meaning and capturing editable text through on-device speech recognition.

## Zhe Nie — niezhe

Zhe’s contribution centers on the server and the journal’s identity and privacy foundations. Zhe’s assigned [Start the server](https://trello.com/c/BkcZve2Y), [Set up the journal on first launch](https://trello.com/c/1MSy5lEA) and [Open settings](https://trello.com/c/QzqGEDSv) features establish the HTTPS runtime, device-bound identity, notice acknowledgment and user settings. These foundations connect native requests to owner-scoped storage and whole-journal deletion, giving feature work a consistent account and privacy boundary. The MVP [similar earlier dreams](https://trello.com/c/qHX6xdEg) and [scene image generation](https://trello.com/c/ODiiIOcr) cards extend the engine with permission-aware historical context and separately stored creative output.

## Zimo Zhu — ethanzhu

Zimo’s contribution centers on returning to and managing the saved journal. Zimo’s assigned [Browse](https://trello.com/c/et7zFmjp), [Reopen](https://trello.com/c/pRtu3ptB) and [Edit](https://trello.com/c/anQRPZmV) features connect the journal list to individual accounts and their editing flow. [Date/tag filtering](https://trello.com/c/s4XhRMCF) helps users locate entries, while [confirmed deletion](https://trello.com/c/0xTW6p9d) gives users deliberate control over removing a dream. The MVP [dream preview](https://trello.com/c/5APZrO7x) and [delete image version](https://trello.com/c/sgTbynbH) cards extend journal browsing and cleanup to saved visual results.

## Project links

The team’s work is tracked on [ShuttleCode’s Trello board](https://trello.com/b/cxQWQ9NF/shuttlecode) and in the [source repository](https://github.com/ShuttleCode-DreamLog/ShuttleCode). The [Whole Project Video](https://youtu.be/pLRb9Q6skvM) presents the project. Team contact: shuttlecode@umich.edu.
