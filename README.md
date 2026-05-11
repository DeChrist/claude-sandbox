# Python AI Samples — Dev Container

End-to-end repository for running Anthropic Python AI samples inside **VS Code Dev Containers**. Open the folder, reopen in container, add your API key, and run.

## Prerequisites

| Requirement | Notes |
|---|---|
| [Docker Desktop](https://docs.docker.com/desktop/) | Must be running and healthy |
| [VS Code](https://code.visualstudio.com/) | Latest stable |
| [Dev Containers extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers) | `ms-vscode-remote.remote-containers` |
| [Anthropic API key](https://console.anthropic.com/) | Required for running samples |

## Quick Start

### 1. Open in container

Open VS Code in this folder, then accept the **"Reopen in Container"** prompt (or open the Command Palette → **Dev Containers: Reopen in Container**).

VS Code builds the container image and automatically runs `make dev-setup`, which installs all dependencies via `uv sync --dev`. This takes ~30 s on first run; subsequent opens are instant.

### 2. Set your API key

Inside the container terminal:

```bash
cp .env.example .env
# Open .env and replace "sk-ant-..." with your real key
```

### 3. Run a sample

```bash
make run-chat      # Basic single-turn chat completion
make run-stream    # Streaming response (tokens printed live)
```

## Development Commands

```
make dev-setup       Install / sync all dependencies (run once)
make run-chat        Run samples/chat_completion.py
make run-stream      Run samples/streaming_response.py
make run-mcp-chat    Run samples/mcp_chat/main.py
make dev-mcp-server  Run MCP server with Inspector UI (Node required)
make test            pytest with coverage report
make lint            Ruff lint with auto-fix
make format          Black auto-format
make type-check      mypy strict check
make check           lint + type-check + test  (full quality gate)
make clean           Remove .venv, caches, build artefacts
```

### MCP Inspector (interactive server testing)

`make dev-mcp-server` launches the [MCP Inspector](https://github.com/modelcontextprotocol/inspector) — a browser UI for calling tools, reading resources, and running prompts against a live MCP server.

```bash
make dev-mcp-server
# Inspector prints a URL like:
# http://localhost:6274/?MCP_PROXY_AUTH_TOKEN=<token>
```

Open that URL in your browser. VS Code detects and forwards the required ports (**6274** UI, **6277** proxy) automatically when the server starts.

> The `HOST=0.0.0.0` env var is set in the Makefile target so VS Code's port forwarding can reach both processes (they default to IPv6-only `localhost`, which the dev container tunnel cannot reach).

## Project Structure

```
.
├── .devcontainer/
│   ├── devcontainer.json    VS Code Dev Container runtime config
│   └── Dockerfile           Python 3.11 image with uv pre-installed
├── .vscode/
│   ├── settings.json        Container-scoped editor settings
│   ├── extensions.json      Recommended extensions (auto-installed)
│   └── launch.json          Debugger launch profiles
├── samples/
│   ├── chat_completion.py   Single-turn Anthropic chat sample
│   └── streaming_response.py  Live-streaming tokens sample
│   └── mcp_chat/            MCP chat sample app (Anthropic + MCP)
│       ├── main.py
│       ├── mcp_client.py
│       ├── mcp_server.py
│       ├── core/
│       └── README.md
├── src/
│   ├── __init__.py
│   ├── config.py            Typed env config + API key validation
│   └── utils.py             Logging setup + retry/backoff helper
├── tests/
│   ├── conftest.py          Shared pytest fixtures
│   ├── test_config.py       Config validation tests
│   └── test_utils.py        Retry decorator tests
├── .env.example             Template — copy to .env, never commit .env
├── .gitignore
├── LICENSE                  MIT license terms
├── Makefile                 Developer task commands
├── pyproject.toml           Project metadata + dependencies
├── uv.lock                  Reproducible dependency lockfile
└── README.md
```

## Environment Variables

| Variable | Required | Default | Description |
|---|---|---|---|
| `ANTHROPIC_API_KEY` | **Yes** | — | Your Anthropic API key |
| `ANTHROPIC_MODEL` | No | `claude-3-5-sonnet-20241022` | Model to use |
| `ANTHROPIC_MAX_TOKENS` | No | `1024` | Max tokens in response |

## Debugging

Use the pre-configured VS Code debugger profiles:

- **Run: chat_completion** — launch and step through `samples/chat_completion.py`
- **Run: streaming_response** — launch and debug `samples/streaming_response.py`
- **Run: mcp_chat** — launch and debug `samples/mcp_chat/main.py`
- **Pytest: all tests** — run the full test suite inside the debugger

Set a breakpoint anywhere in `.py` files and press `F5`.

## Adding a New Sample

1. Create `samples/<name>.py` and import shared helpers:
   ```python
   from src.config import get_config
   from src.utils import setup_logging, retry_with_backoff
   ```
2. Add a `make run-<name>` target in `Makefile`.
3. Optionally add a launch profile in `.vscode/launch.json`.

## Adding Dependencies

```bash
uv add <package>          # runtime dependency
uv add --dev <package>    # dev-only dependency
```

Both commands update `pyproject.toml` and `uv.lock` automatically.

## Troubleshooting (macOS + Docker Desktop)

| Symptom | Cause | Fix |
|---|---|---|
| First build is slow | Large base image download | Expected once; later builds use layer cache |
| `api.anthropic.com` unreachable | Docker DNS hiccup | Restart Docker Desktop (not just the container) |
| `python: command not found` | `.venv` not initialised | Run `make dev-setup` in the container terminal |
| Packages missing after rebuild | Deps need re-sync | Run `uv sync --dev` or `make dev-setup` |
| Port 8000/8001 conflict | Another process bound | Kill the process or change `forwardPorts` in `.devcontainer/devcontainer.json` |

### Apple Silicon (M1 / M2 / M3)

The base image is multi-arch. If a package has ARM64 compatibility issues, add this to `.devcontainer/devcontainer.json` to run under Rosetta 2:

```json
"runArgs": ["--platform", "linux/amd64"]
```

This is slower but maximally compatible with x86_64-targeting packages.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
