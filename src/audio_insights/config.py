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


# Global config instance
config = Config()
