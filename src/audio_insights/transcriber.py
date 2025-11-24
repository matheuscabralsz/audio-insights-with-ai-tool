"""Audio transcription using OpenAI Whisper API."""

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from openai import OpenAI


# Supported audio formats for Whisper API
SUPPORTED_FORMATS = {".mp3", ".mp4", ".mpeg", ".mpga", ".m4a", ".wav", ".webm"}
MAX_FILE_SIZE = 25 * 1024 * 1024  # 25MB in bytes


@dataclass
class TranscriptionResult:
    """Result of audio transcription."""

    text: str
    language: Optional[str] = None
    duration: Optional[float] = None


class TranscriptionError(Exception):
    """Custom exception for transcription errors."""

    pass


class Transcriber:
    """Handles audio transcription using OpenAI Whisper API."""

    def __init__(self, api_key: str):
        """Initialize transcriber with OpenAI API key.

        Args:
            api_key: OpenAI API key for authentication.
        """
        self.client = OpenAI(api_key=api_key)

    def transcribe(
        self,
        file_path: str,
        language: Optional[str] = None,
        timestamps: bool = False,
    ) -> TranscriptionResult:
        """Transcribe an audio file.

        Args:
            file_path: Path to the audio file.
            language: Optional language code (e.g., 'en', 'pt', 'es').
            timestamps: Whether to include timestamps (not yet fully implemented).

        Returns:
            TranscriptionResult with the transcript text.

        Raises:
            TranscriptionError: If transcription fails due to file issues or API errors.
        """
        # Validate file
        self._validate_file(file_path)

        try:
            # Open and transcribe the file
            with open(file_path, "rb") as audio_file:
                # Prepare transcription parameters
                transcription_params = {
                    "model": "whisper-1",
                    "file": audio_file,
                }

                # Add language if specified
                if language:
                    transcription_params["language"] = language

                # Add response format for timestamps if requested
                if timestamps:
                    transcription_params["response_format"] = "verbose_json"
                    transcription_params["timestamp_granularities"] = ["word"]

                # Call Whisper API
                response = self.client.audio.transcriptions.create(**transcription_params)

                # Extract text from response
                if isinstance(response, str):
                    text = response
                else:
                    text = response.text

                # Create result
                result = TranscriptionResult(text=text)

                # Add language if available in response
                if hasattr(response, "language"):
                    result.language = response.language

                # Add duration if available in response
                if hasattr(response, "duration"):
                    result.duration = response.duration

                return result

        except FileNotFoundError:
            raise TranscriptionError(f"File not found: {file_path}")
        except PermissionError:
            raise TranscriptionError(f"Permission denied reading file: {file_path}")
        except Exception as e:
            # Handle API errors and other exceptions
            error_msg = str(e)
            if "rate_limit" in error_msg.lower():
                raise TranscriptionError(
                    "OpenAI API rate limit exceeded. Please try again in a moment."
                )
            elif "invalid_api_key" in error_msg.lower() or "authentication" in error_msg.lower():
                raise TranscriptionError(
                    "Invalid OpenAI API key. Please check your OPENAI_API_KEY."
                )
            else:
                raise TranscriptionError(f"Transcription failed: {error_msg}")

    def _validate_file(self, file_path: str) -> None:
        """Validate that the audio file exists and is supported.

        Args:
            file_path: Path to the audio file.

        Raises:
            TranscriptionError: If file validation fails.
        """
        path = Path(file_path)

        # Check if file exists
        if not path.exists():
            raise TranscriptionError(
                f"File not found: {file_path}\n"
                f"Please check the path and try again."
            )

        # Check if it's a file (not a directory)
        if not path.is_file():
            raise TranscriptionError(f"Path is not a file: {file_path}")

        # Check file extension
        if path.suffix.lower() not in SUPPORTED_FORMATS:
            supported_list = ", ".join(sorted(SUPPORTED_FORMATS))
            raise TranscriptionError(
                f"Unsupported file format: {path.suffix}\n"
                f"Supported formats: {supported_list}"
            )

        # Check file size
        file_size = path.stat().st_size
        if file_size > MAX_FILE_SIZE:
            size_mb = file_size / (1024 * 1024)
            raise TranscriptionError(
                f"File too large: {size_mb:.1f}MB (maximum is 25MB)\n"
                f"Please split or compress the audio file."
            )

        # Check if file is readable
        if not os.access(file_path, os.R_OK):
            raise TranscriptionError(f"File is not readable: {file_path}")
