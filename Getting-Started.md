# Getting Started

This page lists the tools, libraries, SDKs, and APIs DreamLog will rely on directly, with links to their documentation. It follows the [course's GitHub Wiki requirements](https://eecs4982.eecs.umich.edu/mde/EGMStoryMap#what-to-submit); packages installed automatically as transitive dependencies are omitted. The selected stack and delivery stages come from [[Project Architecture and Features]], especially Sections 2, 4.1, 4.3.1, and 4.3.10.

## Front-End — Native iOS

The app targets iOS 26 or later and is built on a Mac with Xcode 26 or later, Swift language mode 6, and SwiftUI. The frameworks below are provided by Apple's SDK; SQLite is available through the system `SQLite3` module.

| Direct tool, language, or SDK | Use in DreamLog |
| --- | --- |
| [Swift](https://developer.apple.com/documentation/swift) | iOS application language. |
| [SwiftUI](https://developer.apple.com/documentation/swiftui/) | Journal, recording, dream detail, analysis, discussion, check-in, pattern, and visual screens. |
| [Xcode](https://developer.apple.com/documentation/xcode) | Build, run, debug, and test the iOS app. |
| [Observation](https://developer.apple.com/documentation/observation) | Shared app state through `@Observable` models. |
| [AVFoundation](https://developer.apple.com/documentation/avfoundation/audio-playback-recording-and-processing) | Record and play dream audio with native iOS APIs. |
| [Foundation](https://developer.apple.com/documentation/foundation), including [`URLSession`](https://developer.apple.com/documentation/foundation/urlsession) | Call DreamLog's HTTPS API, upload audio, read streamed replies, download media, and manage private app files. |
| [Security / Keychain Services](https://developer.apple.com/documentation/security/keychain-services) | Keep the app-generated user ID in a device-only, nonsynchronized Keychain item. |
| [UserNotifications](https://developer.apple.com/documentation/usernotifications) | Schedule optional weekly local check-in reminders. |
| [SQLite / `SQLite3`](https://www.sqlite.org/docs.html) | Keep unsent dream drafts and upload/retry metadata on the device. |
| [Swift Testing](https://developer.apple.com/documentation/testing) | Run app unit tests in the `DreamLogTests` target. |

## Back-End — Course-Supported Stack

The backend uses Python 3.14, Starlette on Granian, one in-process worker, SQLite, and private files on the server disk. The directly installed runtime packages are those in the architecture document's Section 4.1.

| Direct tool or library | Use in DreamLog |
| --- | --- |
| [Python](https://www.python.org/doc/) | Back-end language and processing jobs. |
| [uv](https://docs.astral.sh/uv/) | Pin Python, manage packages and the lockfile, and run the server and tests. |
| [Starlette](https://starlette.dev/) | HTTP endpoints for dreams, audio, tasks, analysis, discussions, profile memories, check-ins, and later patterns and visuals. |
| [Granian](https://github.com/emmett-framework/granian) | Serve the Starlette ASGI application with HTTPS and HTTP/2. |
| [httpx with HTTP/2 (`httpx[http2]`)](https://www.python-httpx.org/http2/) | One shared asynchronous client for calls to Gemini/Veo, streamed text, and media downloads. |
| [msgspec](https://jcristharif.com/msgspec/) | Encode/decode JSON and validate request and provider-response structures. |
| [SQLite](https://www.sqlite.org/docs.html) and [aiosqlite](https://aiosqlite.omnilib.dev/en/stable/) | Store records, revisions, outputs, conversations, permissions, and task state with asynchronous direct SQL access and WAL mode. |
| [uvloop](https://github.com/MagicStack/uvloop) | Event loop used by the backend server. |
| [sse-starlette (installed as `sse_starlette`)](https://github.com/sysid/sse-starlette) | Send server-sent events for discussion and weekly check-in replies. |
| [tzdata](https://pypi.org/project/tzdata/) / Python [`zoneinfo`](https://docs.python.org/3/library/zoneinfo.html) | Supply time-zone data and validate users' time zones for dated context and check-ins. |
| [pytest](https://docs.pytest.org/en/stable/) and [pytest-asyncio](https://pytest-asyncio.readthedocs.io/en/stable/) | Development dependencies for backend tests, including asynchronous handlers and workers. |

## External AI APIs — Base Arc A

All provider requests originate on the backend through httpx. The server keeps `GEMINI_API_KEY` in its environment; the phone sends its own user credential to DreamLog's API. Model identifiers are deployment configuration, chosen and checked before the increment that first uses each adapter.

The endpoint paths below are relative to `https://generativelanguage.googleapis.com/v1beta` and reflect the selected contracts in Section 4.3.10 of [[Project Architecture and Features]].

| Direct API | Selected endpoint and authentication | Use in DreamLog |
| --- | --- | --- |
| [Gemini audio understanding](https://ai.google.dev/gemini-api/docs/audio) through the [Interactions API](https://ai.google.dev/gemini-api/docs/interactions) | `POST /interactions`; `x-goog-api-key`; model configured as `SPEECH_MODEL`; `store: false`. | Transcribe uploaded speech into editable dream text. Save usable text before cleaning up temporary audio. |
| [Gemini OpenAI-compatible Chat Completions API](https://ai.google.dev/gemini-api/docs/openai) | `POST /openai/chat/completions`; `Authorization: Bearer <key>`; model configured as `TEXT_MODEL`. | Generate summaries, descriptive tags, automatic analysis, streamed discussion/check-in replies, and proposed memory summaries. Later stages also use it for pattern matching and scene preparation. |

## Stretch Dependencies — Arc C, Then Arc D

Arc C is Stretch Goal 1 (pattern discovery and meaning-based history search). Arc D is Stretch Goal 2 (still images first, short video subsequently). These integrations are added at their scheduled increments rather than required for the Arc A base.

| Direct library or API | Selected endpoint or installation | Use in DreamLog |
| --- | --- | --- |
| [Gemini Embeddings API](https://ai.google.dev/gemini-api/docs/embeddings) | `POST /models/<model>:embedContent`; `x-goog-api-key`; `EMBEDDING_MODEL`. | Arc C, Increment 8: embed dream evidence and search queries for semantic matching. |
| [sqlite-vector](https://github.com/sqliteai/sqlite-vector) | Install the Python package with `uv add sqliteai-vector`. | Arc C, Increment 8: store and compare vectors in SQLite using exact per-user full scans. Confirm platform support and the project's license eligibility before this increment. |
| [Gemini image generation](https://ai.google.dev/gemini-api/docs/image-generation) through the [Interactions API](https://ai.google.dev/gemini-api/docs/interactions) | `POST /interactions`; `x-goog-api-key`; `IMAGE_MODEL`; `store: false`. | Arc D, Increment 9: generate still images from dream-derived scene descriptions and save media versions. |
| [Veo video generation in the Gemini API](https://ai.google.dev/gemini-api/docs/video) | `POST /models/<model>:predictLongRunning`, then `GET /<name>` for the returned operation; `x-goog-api-key`; `VIDEO_MODEL`. | Arc D, Increment 10: generate short videos. The backend tracks the saved operation and downloads the completed media. |
| [FFmpeg / ffprobe](https://ffmpeg.org/documentation.html) | Ubuntu system package `ffmpeg`; installed at initial server deployment and used by Arc D. | Read generated media dimensions/durations and create image/video thumbnails. |

## Server and Deployment Tools

| Direct tool or service | Use in DreamLog |
| --- | --- |
| [Ubuntu](https://documentation.ubuntu.com/server/) on [Google Cloud Compute Engine](https://cloud.google.com/compute/docs) or [Amazon EC2](https://docs.aws.amazon.com/ec2/) | One application VM with a reserved/static IP address, a SQLite database file, and private audio/media directories. The team chooses one cloud provider. |
| [systemd](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html) | Run and restart the backend service on Ubuntu. |
| [OpenSSL](https://docs.openssl.org/master/man1/openssl-req/) | Create the self-signed HTTPS certificate that test phones and simulators must trust. |
| [Git](https://git-scm.com/doc), [curl](https://curl.se/docs/) and [GNU Wget](https://www.gnu.org/software/wget/manual/wget.html) | Clone the source repository, make provider trial requests, and fetch the course certificate configuration. |

For project creation and build/test commands, see Section 4.1 of [[Project Architecture and Features]]. Section 4.3.1 specifies server configuration and deployment; Section 4.4.5 specifies the app's server address and certificate trust. Before each AI integration starts, follow Section 4.1's deployment checks for the selected model, endpoint contract, quota, and applicable provider terms. Provider retention terms must be confirmed before voice processing or real-dream use as specified there. Forum and sleep-data integrations remain later work, with no API selected yet.
