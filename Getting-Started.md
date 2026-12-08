# Getting Started

This guide builds the native iOS app and its HTTPS backend from a fresh checkout. The inspected source is [`4ffed0c`](https://github.com/ShuttleCode-DreamLog/ShuttleCode/commit/4ffed0c), with SQLite schema v12. Use invented sample dreams for the course build. [[Project Architecture and Features]] explains the engine; [[View UI/UX|View-UI-UX]] explains the interactions.

## Install and clone

Use a Mac with Xcode 26 or later, an iOS 26+ simulator and Swift 6 mode; repository metadata was last upgraded with Xcode 27. Install Xcode from Apple’s Mac App Store, open it once to finish component installation, and select it in Xcode → Settings → Locations → Command Line Tools. Install an iOS runtime using Apple’s [additional Xcode components instructions](https://developer.apple.com/documentation/xcode/downloading-and-installing-additional-xcode-components). The checked-in project needs no project generator, CocoaPods or third-party Swift package installation.

Install [uv using its installation instructions](https://docs.astral.sh/uv/getting-started/installation/). Git is supplied with Xcode Command Line Tools (`xcode-select --install` if needed); verify `git --version` and `openssl version` in Terminal. uv installs the pinned Python 3.14 environment and the packages in `backend/uv.lock`.

```sh
git clone https://github.com/ShuttleCode-DreamLog/ShuttleCode.git
cd ShuttleCode
```

A private repository requires GitHub access. All following commands start from this checkout unless a block explicitly changes directory.

## Configure AI and start the backend

For working AI features, install and initialize the [Google Cloud CLI](https://docs.cloud.google.com/sdk/docs/install-sdk). Follow Google’s [Vertex AI getting-started setup](https://cloud.google.com/vertex-ai/generative-ai/docs/start/quickstarts/quickstart-multimodal) to select a project with billing, enable Vertex AI, and grant the development account permission to call the models. The repository’s team-project default is not a credential or a grant of access. Use your own authorized project or an account already granted access by the team.

```sh
gcloud auth login
export VERTEX_PROJECT='YOUR_AUTHORIZED_PROJECT_ID'
./scripts/run-local.sh
```

Replace the project placeholder before running. The launcher runs `uv sync --locked`, creates a local TLS certificate and private key when absent, and starts one Granian worker on port 8443. The database and TLS material stay in ignored `backend/.local/`. Keep this terminal running; Xcode does not start the server. Without valid provider access, records still save and load, but AI tasks report a configuration failure. Saving a dream can schedule provider work, so use sample data even during local development.

The launcher configures `VERTEX_TOKEN_COMMAND=gcloud auth print-access-token`; the backend refreshes OAuth tokens as needed. A named gcloud configuration can be selected through `CLOUDSDK_ACTIVE_CONFIG_NAME`. Do not export a fixed `VERTEX_ACCESS_TOKEN` for ordinary development because that override is not refreshed. No Google SDK or AI credential belongs in the iOS app: the backend calls the provider over HTTP.

| Environment setting | Launcher default and purpose |
| --- | --- |
| `VERTEX_PROJECT` | `dreamlog-511515`; replace with the project your account may access |
| `TEXT_MODEL` | `gemini-3.1-flash-lite`; text organization, analysis and discussion |
| `EMBEDDING_MODEL` | `gemini-embedding-001`; 768-dimensional vectors for search and patterns |
| `IMAGE_MODEL`, `IMAGE_LOCATION` | `gemini-3.1-flash-image`, `global`; scene generation |
| `DATA_DIR` | `backend/.local/data`; SQLite and local server state |
| `TLS_CERT`, `TLS_KEY`, `PORT` | Local generated certificate/key and port `8443` |

These are the defaults in [run-local.sh](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/scripts/run-local.sh), not a claim of universal model availability. Export overrides before starting if your project uses different supported models. The embedding dimensions must match [config.py](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/backend/config.py). Image generation needs access to the configured image model and consumes image allowance.

## Build and run the iOS app

Open `ios/DreamLog.xcodeproj`, select the DreamLog scheme and an installed iPhone simulator, and boot that simulator. In another terminal at the repository root, trust the certificate created by the running local backend:

```sh
DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer xcrun simctl keychain booted add-root-cert backend/.local/server.crt
```

Choose Product → Run. Acknowledge the privacy notice to enter Home, then create a sample dream and reopen it from Journal. Save dream commits the editor; Back/departure also attempt saving. Failed writes retain the draft. Life notes require explicit saving. AI results arrive through task notifications after the source record has saved. Dictation requires microphone permission and a supported on-device speech language; Apple may download the language model on first use. If unavailable in the selected simulator, test dictation on a supported physical device or use typed input.

To build from the terminal, first list installed simulators and replace the destination placeholder with one of their names:

```sh
DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer xcrun simctl list devices available
DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer xcodebuild build \
  -project ios/DreamLog.xcodeproj -scheme DreamLog -configuration Debug \
  -destination 'platform=iOS Simulator,name=<installed iPhone simulator>'
```

Debug uses `https://127.0.0.1:8443`; Release uses `https://34.66.84.214`. Keep everyday work on the local backend. `DREAMLOG_SERVER_URL` is the HTTPS origin without `/v1`; it can be overridden on a build command for a specific deployment check. A physical phone cannot reach the Mac through loopback: use the Mac’s reachable LAN address, a certificate with that address in its subjectAltName, the matching build-setting override, and explicit certificate trust on the phone. Select your own signing team locally. The [physical-device setup and troubleshooting guide](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/docs/LocalDevelopment.md) gives the related local configuration.

## Direct dependencies and how they are incorporated

Every Python dependency below is declared in [pyproject.toml](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/backend/pyproject.toml) and installed by `uv sync --locked` through the launcher. There is no need to install them individually or change the lockfile. This table lists direct dependencies rather than their transitive packages.

| Dependency | Role and incorporation |
| --- | --- |
| Xcode, Swift and iOS SDK | Build the checked-in project; install Xcode and its iOS component as described above |
| Apple SwiftUI, Observation, Foundation, UIKit | Native interface, observable state, dates and networking; supplied by the iOS SDK |
| Apple Security, CryptoKit, SQLite3 | Device-only identity, notice fingerprint and local draft database; supplied by the iOS SDK |
| Apple AVFoundation and Speech | Microphone and on-device `SpeechAnalyzer`; supplied by the iOS SDK, language assets installed through Apple’s runtime API |
| Apple PhotosUI, Network, UserNotifications | Note-photo picking, reconnection observation and local notification support; supplied by the iOS SDK |
| Swift Testing and XCTest | Unit/UI verification; supplied by Xcode |
| uv, Python 3.14 | Install uv above; the pinned Python environment is resolved by uv |
| Starlette, Granian, uvloop | ASGI routes, HTTPS serving and event loop; installed from the lockfile |
| aiosqlite, sqliteai-vector | SQLite access and vector extension; installed from the lockfile, extension loaded at backend startup |
| httpx with HTTP/2 support | Provider HTTP and streaming requests; installed from the lockfile |
| msgspec, sse-starlette, tzdata | JSON validation, server-sent events and timezone data; installed from the lockfile |
| pytest, pytest-asyncio | Backend tests; installed with the default development dependency group |
| Google Cloud CLI and Vertex AI APIs | OAuth and server-side text/embedding/image generation; use the installation and project-setup instructions above |
| Git, OpenSSL, Ubuntu/systemd | Checkout, certificates and bare-metal deployment; Git/OpenSSL verified above, service setup below |

## Verify locally

With the local server running, execute the backend tests and HTTPS smoke check from a second terminal:

```sh
cd backend
uv run --locked pytest -q
uv run --locked python tests/smoke_https.py
```

From the repository root, run isolated app tests with the same installed simulator selected for the build:

```sh
DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer xcodebuild test \
  -project ios/DreamLog.xcodeproj -scheme DreamLog \
  -destination 'platform=iOS Simulator,name=<installed iPhone simulator>'
```

`DreamLogHTTPS` runs backend integration and `DreamLogUI` runs UI interactions. For these schemes, first start the local backend and trust its certificate, then substitute the scheme name and add `-parallel-testing-enabled NO`. These are reproducible commands, not a new test-pass claim for this documentation edit.

## Set up the Ubuntu backend

Use the course Ubuntu VM setup and clone the repository at `/home/ubuntu/dreamlog`, matching the checked-in service unit. Install uv for that user, run `uv sync --locked` in `/home/ubuntu/dreamlog/backend`, and create a private writable persistent directory at `/home/ubuntu/dreamlog-data`. SQLite is created and upgraded at startup; no manual schema import is needed. Use one application worker with the existing database/task design.

Create `/home/ubuntu/.env.sys` with mode `600`. The committed `environment.example` is only a starting point: it omits the required model fields, so include the complete settings below. Replace the project and certificate paths with your own deployment values; configure a VM service account with permission to call Vertex AI and appropriate Cloud API access. Without a token-command override, the provider adapter obtains OAuth credentials from VM metadata.

```dotenv
DATA_DIR=/home/ubuntu/dreamlog-data
VERTEX_PROJECT=YOUR_AUTHORIZED_PROJECT_ID
TEXT_MODEL=gemini-3.1-flash-lite
EMBEDDING_MODEL=gemini-embedding-001
IMAGE_MODEL=gemini-3.1-flash-image
IMAGE_LOCATION=global
TLS_CERT=/home/ubuntu/dreamlog.crt
TLS_KEY=/home/ubuntu/dreamlog.key
PORT=443
```

Supply a certificate matching the endpoint and keep its private key private. The course’s self-signed certificate must be explicitly trusted by each test device. From the repository root on Ubuntu, install and start the existing unit:

```sh
sudo cp backend/deploy/dreamlog.service /etc/systemd/system/dreamlog.service
sudo systemctl daemon-reload
sudo systemctl enable --now dreamlog
sudo systemctl status dreamlog
sudo journalctl -u dreamlog -n 100 --no-pager
```

The unit runs Starlette through Granian HTTPS as `ubuntu`, using the private environment file. After a later code update, run `uv sync --locked` in `backend/` and restart the unit. The historical [deployment record](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/docs/ProductionTransition.md) records prior deployments; it is not evidence that this documentation revision was deployed.

## Recovery

For connection failures, check the running process, configured origin, port and certificate trust. For provider failures, check project authorization and model configuration; source records remain saved. If sqlite-vector cannot load, investigate the platform/extension error rather than interpreting absent patterns as absent dream evidence. Preserve draft input when resolving save errors or conflicts. A Keychain failure requires retry with the signed app and accessible device; the app does not create a temporary identity.

Use Settings → Delete my journal for a complete reset. Uninstalling alone does not reliably clear Keychain or server records. Schema mismatches require a supported migration, never silent database replacement.
