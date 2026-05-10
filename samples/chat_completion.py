#!/usr/bin/env python3
"""Basic Anthropic chat completion sample.

Usage (inside Dev Container):
    uv run python samples/chat_completion.py
    make run-chat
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

    message = client.messages.create(
        model=config.model,
        max_tokens=config.max_tokens,
        messages=[
            {
                "role": "user",
                "content": "What is 1 + 1? Respond in exactly one sentence.",
            }
        ],
    )

    print("Response:")
    print(message.content[0].text)  # type: ignore[union-attr]


if __name__ == "__main__":
    main()
