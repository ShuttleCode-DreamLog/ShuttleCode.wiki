# Getting Started

> Proposed direct dependencies for DreamLog. The iOS app will be native, as required by EECS 498-002. Python + Starlette + Granian is the proposed choice from the course-supported back-end stacks. The project repository does not yet contain application code, so this list describes the intended stack rather than installed packages.

## Front-End — Native iOS

| Direct tool, language, or SDK | Use in DreamLog |
| --- | --- |
| [Swift](https://developer.apple.com/documentation/swift) | iOS application language. |
| [SwiftUI](https://developer.apple.com/documentation/swiftui/) | Journal, recording, dream detail, and reflection screens. |
| [Xcode](https://developer.apple.com/documentation/xcode) | Build, run, debug, and test the iOS app. |
| [AVFoundation](https://developer.apple.com/documentation/avfoundation/audio-playback-recording-and-processing) | Record and play dream audio with native iOS APIs. |
| [Foundation `URLSession`](https://developer.apple.com/documentation/foundation/urlsession) | Send saved audio and text to the back-end API. |
| [SQLite3](https://www.sqlite.org/index.html) | Keep local dream drafts and retry metadata on the device. |

## Back-End — Proposed Course-Supported Stack

| Direct tool, library, or API | Use in DreamLog |
| --- | --- |
| [Python](https://www.python.org/doc/) | Back-end language and processing jobs. |
| [Starlette](https://starlette.dev/) | HTTP endpoints for records, audio uploads, transcription jobs, and reflection threads. |
| [Granian](https://github.com/emmett-framework/granian) | ASGI server for the Starlette application. |
| [SQLite3 / Python `sqlite3`](https://docs.python.org/3/library/sqlite3.html) | Store dream records, revisions, job states, transcripts, summaries, and conversation turns. |
| [OpenAI Python SDK](https://github.com/openai/openai-python) | Call the two OpenAI APIs below from the server; its automatically installed dependencies are omitted. |
| [OpenAI Audio Transcriptions API](https://developers.openai.com/api/reference/resources/audio/subresources/transcriptions/methods/create) | Convert recorded dream audio to editable text; `gpt-4o-mini-transcribe` is a candidate model. |
| [OpenAI Responses API](https://developers.openai.com/api/reference/resources/responses/methods/create) | Generate optional summaries, tags, and private reflection responses. |

## Conditional Dependency

| Add only if needed | Use |
| --- | --- |
| [sqlite-vector](https://github.com/sqliteai/sqlite-vector) | Vector retrieval for a later history-search or pattern-finding scope. Arc A and Arc C do not require it. |

The iOS app sends audio and reflection requests to the Python back end; only the server holds the OpenAI API key. Packages installed automatically as dependencies of the listed tools are intentionally omitted. See [[Project Architecture and Features]] for the proposed workflow and the remaining decisions.
