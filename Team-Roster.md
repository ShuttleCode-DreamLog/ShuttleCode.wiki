# Team Roster

Contributions follow the 19 Skeletal and nine MVP feature assignments in the team-provided Trello export, checked 8 December 2026. Linked cards identify responsibility, not exclusive authorship. [[Code Review]] lists modules and backup speakers.

## Liangzhao Chen — leonzc

Liangzhao leads the project's database work. He wrote most revisions of the backend's SQLite schema, including the pattern, vector and task tables that the AI features build on, and kept every revision an additive upgrade applied in one transaction so that existing journals survive. He also built the persistent task worker that queues AI work beside each save, tested many users writing and reading at once, and deployed updates to the course server while the team used it. On the feature side he handles [dream capture and saving](https://trello.com/c/8pXpCKfY), [queued synchronization](https://trello.com/c/KcGb280v) and [retaining image versions](https://trello.com/c/aqjjRATy), which preserve writing across interrupted saves, reconcile revisions and keep generated images available when users return.

## Danqi Hu — danqihu

Danqi handles [AI summaries and tags](https://trello.com/c/isL2qYBp), [recurring patterns](https://trello.com/c/CRNQT8kA) and their [rename](https://trello.com/c/DKUsAZMh), [split](https://trello.com/c/SHV1aOHU) and [dismiss](https://trello.com/c/5QlcxvsX) controls. [Follow-up discussion](https://trello.com/c/D1DFZvaM) and [saving discussion content](https://trello.com/c/g55LHLmR) extend that work from organizing dreams to continued reflection and deliberate updates to the journal.

## Yushan Wei — yushanwe

Yushan handles [life notes](https://trello.com/c/dAE6Cxjt), [source-linked analysis](https://trello.com/c/ReBqe5jU), [life-note context](https://trello.com/c/8inxSMm5) and [AI exclusions](https://trello.com/c/cRlC2DIQ). [Natural-language search](https://trello.com/c/M4AE2z4c) helps users find relevant history, while [voice input](https://trello.com/c/J6AVELYH) converts speech into editable dream text on the phone.

## Zhe Nie — niezhe

Zhe handles the [server](https://trello.com/c/BkcZve2Y), [first-launch setup](https://trello.com/c/1MSy5lEA) and [settings](https://trello.com/c/QzqGEDSv), establishing HTTPS, device identity, privacy acknowledgment and owner-scoped storage. [Historical dream retrieval](https://trello.com/c/qHX6xdEg) and [scene image generation](https://trello.com/c/ODiiIOcr) add permission-aware context and separately stored creative output.

## Zimo Zhu — ethanzhu

Zimo handles journal [browsing](https://trello.com/c/et7zFmjp), [reopening](https://trello.com/c/pRtu3ptB), [editing](https://trello.com/c/anQRPZmV), [filtering](https://trello.com/c/s4XhRMCF) and [confirmed deletion](https://trello.com/c/0xTW6p9d). [Preview selection](https://trello.com/c/5APZrO7x) and [image deletion](https://trello.com/c/sgTbynbH) extend journal presentation and cleanup to saved visual results.

Team contact: shuttlecode@umich.edu · [Trello board](https://trello.com/b/cxQWQ9NF/shuttlecode) · [Source repository](https://github.com/ShuttleCode-DreamLog/ShuttleCode)
