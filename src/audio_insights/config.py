"""Configuration management for audio insights."""

import os
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv


class Config:
    """Configuration loader and validator."""

    def __init__(self):
        """Initialize configuration by loading environment variables."""
        # Load .env file from the current directory or parent directories
        load_dotenv()

        self.openai_api_key = os.getenv("OPENAI_API_KEY")
        self.anthropic_api_key = os.getenv("ANTHROPIC_API_KEY")
        self.default_analysis_prompt = os.getenv(
            "DEFAULT_ANALYSIS_PROMPT",
            "Provide a summary and key insights from this transcript"
        )

    def validate_openai_key(self) -> None:
        """Validate that OpenAI API key is configured.

        Raises:
            ValueError: If OPENAI_API_KEY is not set.
        """
        if not self.openai_api_key:
            raise ValueError(
                "OPENAI_API_KEY is not set. Please set it in your .env file or "
                "environment variables. Get your key at: https://platform.openai.com/api-keys"
            )

    def is_claude_available(self) -> bool:
        """Check if Claude analysis is available.

        Returns:
            bool: True if ANTHROPIC_API_KEY is configured.
        """
        return bool(self.anthropic_api_key)

    def validate_anthropic_key(self) -> None:
        """Validate that Anthropic API key is configured.

        Raises:
            ValueError: If ANTHROPIC_API_KEY is not set.
        """
        if not self.anthropic_api_key:
            raise ValueError(
                "ANTHROPIC_API_KEY is not set. Claude analysis is not available. "
                "Please set it in your .env file or environment variables. "
                "Get your key at: https://console.anthropic.com/settings/keys"
            )


# Global config instance
config = Config()
