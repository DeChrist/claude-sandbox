.DEFAULT_GOAL := help

PYTHON = .venv/bin/python

.PHONY: help dev-setup run-chat run-stream run-mcp-chat dev-mcp-server test lint format type-check check clean

help:
	@echo "Available commands:"
	@echo "  make dev-setup     Install / sync all dependencies"
	@echo "  make run-chat      Run the chat completion sample"
	@echo "  make run-stream    Run the streaming response sample"
	@echo "  make run-mcp-chat  Run the MCP chat sample"
	@echo "  make dev-mcp-server  Run MCP server with Inspector UI (needs Node)"
	@echo "  make test          Run tests with coverage"
	@echo "  make lint          Ruff lint (auto-fix)"
	@echo "  make format        Black auto-format"
	@echo "  make type-check    mypy strict type-checking"
	@echo "  make check         lint + type-check + test (full quality gate)"
	@echo "  make clean         Remove .venv, caches, build artifacts"

dev-setup:
	uv sync --dev
	@echo ""
	@echo "✓ Dev environment ready"
	@echo "  Copy .env.example -> .env and fill in ANTHROPIC_API_KEY"
	@echo "  Then run:  make run-chat"

run-chat:
	uv run python samples/chat_completion.py

run-stream:
	uv run python samples/streaming_response.py

run-mcp-chat:
	uv run python samples/mcp_chat/main.py

dev-mcp-server:
	HOST=0.0.0.0 uv run mcp dev samples/mcp_chat/mcp_server.py

test:
	uv run pytest tests/ -v --cov=src --cov-report=term-missing

lint:
	uv run ruff check src/ samples/ tests/ --fix

format:
	uv run black src/ samples/ tests/

type-check:
	uv run mypy src/

check: lint type-check test

clean:
	rm -rf .venv __pycache__ .pytest_cache .ruff_cache .mypy_cache dist *.egg-info
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null; true
