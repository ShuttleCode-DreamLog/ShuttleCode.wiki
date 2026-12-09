# Code Review

This review covers the nine features added for MVP, following the team’s [Trello assignments](https://trello.com/b/cxQWQ9NF/shuttlecode). Each owner prepares the implementation and failure paths for their linked cards; the existing backup assignments are retained.

| Primary owner | Completed MVP cards | Implementation to explain | Backup speaker |
| --- | --- | --- | --- |
| Liangzhao Chen | [Keep an image version](https://trello.com/c/aqjjRATy) | `Visuals.swift`, `visuals.py`, `dream_visuals`: retain generated results across navigation/restart and tie each result to its scene and source revision | Danqi Hu |
| Danqi Hu | [Ask a follow-up question](https://trello.com/c/D1DFZvaM), [Save a fact from a discussion](https://trello.com/c/g55LHLmR) | `Discussion.swift`, `discussion.py`, `streams.py`: streamed replies, persisted context, and explicit handoff to editors | Yushan Wei |
| Yushan Wei | [Natural-language search](https://trello.com/c/M4AE2z4c), [Voice and editable transcript](https://trello.com/c/J6AVELYH) | `JournalModel.swift`, `dreams.py`, `Dictation.swift`, `DreamEditor.swift`: ranked retrieval and on-device speech feeding the ordinary text-save path | Zhe Nie |
| Zhe Nie | [Include similar earlier dreams](https://trello.com/c/qHX6xdEg), [Generate a scene image](https://trello.com/c/ODiiIOcr) | `analysis.py`, `visuals.py`, `providers.py`, `tasks.py`: eligible historical retrieval, citations, image dispatch and revision/permission checks | Zimo Zhu |
| Zimo Zhu | [Set dream preview](https://trello.com/c/5APZrO7x), [Delete image version](https://trello.com/c/sgTbynbH) | `Visuals.swift`, `JournalView.swift`, `visuals.py`: selecting a saved preview without generation, authenticated loading and image deletion | Liangzhao Chen |

Source links and data flows are in [[Project Architecture and Features]] and [[View UI/UX|View-UI-UX]].
