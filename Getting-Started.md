# Getting Started

Run commands from the [ShuttleCode repository](https://github.com/ShuttleCode-DreamLog/ShuttleCode) root. Current design: [[Project Architecture and Features]]; screen behavior: [[View UI/UX|View-UI-UX]].

## Requirements

- macOS with Xcode 26 or later and an iOS 26+ simulator for the native app; Swift language mode 6. The current implementation has been built with Xcode 27.
- [uv](https://docs.astral.sh/uv/) for the pinned Python 3.14 environment and locked packages, plus Git and OpenSSL.
- Google Cloud access to the configured Vertex AI project for real AI work. Local CRUD does not require a successful provider call.

## Start the local backend

```sh
./scripts/run-local.sh
```

This installs locked dependencies, creates the local TLS certificate if needed and starts Granian HTTPS on port 8443. Local certificate, private key and data stay in ignored `backend/.local/`. Keep the terminal running; Xcode does not start the backend.

For AI work, authenticate with an account authorized for the team's configured project:

```sh
gcloud auth login
./scripts/run-local.sh
```

If using a named gcloud configuration, select it with `CLOUDSDK_ACTIVE_CONFIG_NAME`. The launcher configures `VERTEX_TOKEN_COMMAND`; the backend refreshes OAuth tokens. The production VM uses its service account. `VERTEX_ACCESS_TOKEN` is a fixed override intended for controlled tests and is not automatically refreshed. Model choices and project are server environment settings.

## Run the iOS app

Open `ios/DreamLog.xcodeproj`, select the DreamLog scheme and an installed iPhone simulator, then boot it. Trust the local certificate:

```sh
DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer xcrun simctl keychain booted add-root-cert backend/.local/server.crt
```

Run the app. Acknowledge privacy, then use Home, the four tabs and the central Add dream button. Dreams retain local drafts and attempt automatic commits; Life notes require explicit saving. Do not commit personal signing overrides.

| Build | Backend |
| --- | --- |
| Debug / everyday tests | `https://127.0.0.1:8443` |
| Release | `https://34.66.84.214` |

`DREAMLOG_SERVER_URL` controls the HTTPS origin. Only shipping checks should explicitly direct Debug/tests at the course server. A physical phone cannot use the Mac's loopback address: use a reachable host with a matching trusted certificate. Certificate setup, phone instructions and recovery are in the [local development guide](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/docs/LocalDevelopment.md).

## Verify

With the local server running, use another terminal:

```sh
cd backend
uv run --locked pytest -q
uv run --locked python tests/smoke_https.py
```

From the repository root, choose an installed simulator name:

```sh
DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer xcodebuild test \
  -project ios/DreamLog.xcodeproj -scheme DreamLog \
  -destination 'platform=iOS Simulator,name=<installed iPhone simulator>'
```

`DreamLog` runs isolated unit tests. `DreamLogHTTPS` enables the backend integration test; `DreamLogUI` runs screen interactions. For those schemes, first run the configured backend and trust its certificate; disable parallel simulator clones with `-parallel-testing-enabled NO`. These are reproducible verification commands, not a claim that they were rerun for this documentation revision.

## Direct dependencies

| Layer | Dependencies and role |
| --- | --- |
| iOS | [SwiftUI](https://developer.apple.com/documentation/swiftui), [Observation](https://developer.apple.com/documentation/observation), Foundation/URLSession, Security/Keychain, SQLite3; Swift Testing and XCTest for verification |
| Backend | [Starlette](https://starlette.dev/), [Granian](https://github.com/emmett-framework/granian), [httpx](https://www.python-httpx.org/), [msgspec](https://jcristharif.com/msgspec/), aiosqlite, uvloop, sse-starlette, tzdata |
| Search/patterns | [sqlite-vector](https://github.com/sqliteai/sqlite-vector) via `sqliteai-vector`; Vertex AI embeddings |
| AI | [Vertex AI](https://cloud.google.com/vertex-ai/docs): backend-only text generation, streaming and embeddings with OAuth |
| Backend tests | pytest, pytest-asyncio |
| Deployment | Ubuntu VM on Google Cloud, systemd, OpenSSL and Granian HTTPS |

Exact declared packages are in [pyproject.toml](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/backend/pyproject.toml) and the committed lockfile. Voice, image/video generation and weekly check-in integrations remain planned; their original designs are in [[Architecture Design History|Architecture-Design-History]].

## Recovery and deployment

Connection failure: check the running backend, configured origin and certificate trust. Provider configuration failure: correct project/token/model settings; saved journal content remains available. Save failure: keep input and retry; do not delete local data to resolve it. Keychain failure: retry with a signed app and accessible device, without fallback IDs. Schema problems require a supported migration, not a reset.

Use Settings → Delete my journal for complete deletion; uninstalling does not reliably erase Keychain or server records. The [production transition guide](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/main/docs/ProductionTransition.md) describes the deployed Ubuntu service and TLS configuration. No container deployment is used.
