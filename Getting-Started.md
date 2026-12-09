# Getting Started

DreamLog runs as a native iOS app with a Python HTTPS backend. Follow these steps to run both on your Mac.

## 1. Set up your environment

Install Xcode 26 or later with an iOS 26+ simulator using Apple’s [component installation guide](https://developer.apple.com/documentation/xcode/downloading-and-installing-additional-xcode-components). Open Xcode once to finish setup, then select it under Settings → Locations → Command Line Tools.

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and the [Google Cloud CLI](https://docs.cloud.google.com/sdk/docs/install-sdk). Git and OpenSSL must also be available. uv installs the project’s pinned Python 3.14 runtime and backend packages automatically.

For AI features, follow the [Vertex AI setup instructions](https://cloud.google.com/vertex-ai/generative-ai/docs/start/quickstarts/quickstart-multimodal) to enable the API and billing in a project your Google account can access.

## 2. Clone the project

```sh
git clone https://github.com/ShuttleCode-DreamLog/ShuttleCode.git
cd ShuttleCode
```

Run the remaining commands from this directory.

## 3. Start the backend

Sign in and replace the placeholder with your authorized Google Cloud project ID:

```sh
gcloud auth login
export VERTEX_PROJECT='YOUR_PROJECT_ID'
./scripts/run-local.sh
```

The script installs locked dependencies, creates a local HTTPS certificate and starts the server at `https://127.0.0.1:8443`. Keep this terminal open. Data and certificates are stored in `backend/.local/`.

The default models are `gemini-3.1-flash-lite` for text, `gemini-embedding-001` for embeddings, and `gemini-3.1-flash-image` for images. If your project uses different supported models, export `TEXT_MODEL`, `EMBEDDING_MODEL` or `IMAGE_MODEL` before starting. Without provider access, journal storage works but AI requests fail.

## 4. Run the iOS app

Open `ios/DreamLog.xcodeproj`, select the **DreamLog** scheme and boot an iPhone simulator. In a second terminal at the repository root, trust the backend certificate:

```sh
DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer xcrun simctl keychain booted add-root-cert backend/.local/server.crt
```

Choose **Product → Run** in Xcode. Acknowledge the privacy notice, then create a sample dream. No third-party Swift packages need to be installed. Use invented sample data for the course build; test voice input on a supported device with microphone access enabled.

Debug builds connect to your local backend; Release builds use the course server. To run on a physical phone, configure a reachable HTTPS address and trusted certificate using the [device setup guide](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/docs/LocalDevelopment.md).

## Dependencies

The launcher installs all backend packages from [pyproject.toml and the lockfile](https://github.com/ShuttleCode-DreamLog/ShuttleCode/tree/4ffed0c/backend). Apple frameworks come with Xcode’s iOS SDK.

| Layer | Direct dependencies |
| --- | --- |
| iOS | SwiftUI, Observation, Foundation, UIKit, Security, CryptoKit, SQLite3, AVFoundation, Speech, PhotosUI, Network, UserNotifications |
| Backend | Starlette, Granian, uvloop, aiosqlite, sqliteai-vector, httpx with HTTP/2, msgspec, sse-starlette, tzdata |
| AI | Google Cloud CLI for local authentication; Vertex AI text, embedding and image APIs |
| Testing | Swift Testing, XCTest, pytest, pytest-asyncio |
| Tools | Xcode, Git, uv, Python 3.14, OpenSSL; Ubuntu and systemd for deployment |

## Deployment and testing

For Ubuntu, use the repository’s [deployment guide](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/docs/ProductionTransition.md#ubuntu-deployment-artifacts) and [systemd unit](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/backend/deploy/dreamlog.service). Install locked packages with `uv sync --locked`; configure `DATA_DIR`, `VERTEX_PROJECT`, `TEXT_MODEL`, `EMBEDDING_MODEL`, `TLS_CERT`, `TLS_KEY` and `PORT` in `/home/ubuntu/.env.sys`. The example environment file omits the required model settings. Give the VM service account Vertex AI access; SQLite initializes automatically at startup.

See the [local development guide](https://github.com/ShuttleCode-DreamLog/ShuttleCode/blob/4ffed0c/docs/LocalDevelopment.md) for test commands, certificate setup and troubleshooting.
