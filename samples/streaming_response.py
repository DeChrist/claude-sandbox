#!/usr/bin/env python3
"""Streaming Anthropic response sample — tokens printed as they arrive.

Usage (inside Dev Container):
    uv run python samples/streaming_response.py
    make run-stream
"""

from __future__ import annotations

import anthropic

from src.config import get_config
from src.utils import setup_logging

setup_logging()


def main() -> None:
    config = get_config()
    client = anthropic.Anthropic(api_key=config.api_key)

    print(f"Model : {config.model}")
    print(f"Tokens: {config.max_tokens}\n")
    print("Response (streaming):")

    with client.messages.stream(
        model=config.model,
        max_tokens=config.max_tokens,
        messages=[
            {
                "role": "user",
                "content": "Count from 1 to 10, one number per line.",
            }
        ],
    ) as stream:
        for text in stream.text_stream:
            print(text, end="", flush=True)

    print("\n\n[stream complete]")


if __name__ == "__main__":
    main()
