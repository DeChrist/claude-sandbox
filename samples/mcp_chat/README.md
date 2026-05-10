# MCP Chat

MCP Chat is a command-line application that combines Anthropic chat with MCP tool and resource integration.

## Prerequisites

- Python 3.11+
- Anthropic API key

## Setup

### Step 1: Configure environment variables

Create or edit the repository-root `.env` file and set:

```
ANTHROPIC_API_KEY=""  # Enter your Anthropic API secret key
CLAUDE_MODEL="claude-3-5-sonnet-20241022"
```

### Step 2: Install dependencies (repository-level)

From the repository root:

```bash
uv sync --dev
```

### Step 3: Run the sample

From the repository root:

```bash
uv run python samples/mcp_chat/main.py
```

Or use the repo command:

```bash
make run-mcp-chat
```

## Usage

### Basic interaction

Type your message and press Enter.

### Document retrieval

Use `@` followed by a document id:

```
> Tell me about @deposition.md
```

### Commands

Use `/` followed by a prompt command and document id:

```
> /summarize deposition.md
```

Tab completion is enabled for commands and document ids.

## Development Notes

- Add or edit documents in `mcp_server.py`.
- This sample intentionally keeps several TODOs in MCP client/server files from the course exercise.
- Linting and typing are run via repository-level tools and commands.
