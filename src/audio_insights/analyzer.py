"""OpenAI-based transcript analysis."""

from typing import Optional

from openai import OpenAI


class AnalysisError(Exception):
    """Custom exception for analysis errors."""

    pass


class Analyzer:
    """Handles transcript analysis using OpenAI API."""

    DEFAULT_PROMPT = """Analyze this transcript and provide:
1. A brief summary (2-3 sentences)
2. Key points and insights
3. Action items (if any)
4. Notable quotes or statements

Transcript:
{transcript}"""

    def __init__(self, api_key: str):
        """Initialize analyzer with OpenAI API key.

        Args:
            api_key: OpenAI API key for authentication.
        """
        self.client = OpenAI(api_key=api_key)

    def analyze(
        self,
        transcript: str,
        prompt: Optional[str] = None,
        model: str = "gpt-4o",
    ) -> str:
        """Analyze a transcript using OpenAI.

        Args:
            transcript: The transcript text to analyze.
            prompt: Custom prompt for analysis. If None, uses DEFAULT_PROMPT.
            model: OpenAI model to use for analysis (default: gpt-4o).

        Returns:
            str: The analysis result from OpenAI.

        Raises:
            AnalysisError: If analysis fails.
        """
        try:
            # Use custom prompt or default
            if prompt:
                # If custom prompt doesn't include the transcript, append it
                if "{transcript}" in prompt:
                    full_prompt = prompt.format(transcript=transcript)
                else:
                    full_prompt = f"{prompt}\n\nTranscript:\n{transcript}"
            else:
                full_prompt = self.DEFAULT_PROMPT.format(transcript=transcript)

            # Call OpenAI Chat API
            response = self.client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": full_prompt}],
                max_tokens=4096,
            )

            # Extract text from response
            if response.choices and len(response.choices) > 0:
                return response.choices[0].message.content
            else:
                raise AnalysisError("Empty response from OpenAI API")

        except Exception as e:
            error_msg = str(e)
            if "rate_limit" in error_msg.lower():
                raise AnalysisError(
                    "OpenAI API rate limit exceeded. Please try again in a moment."
                )
            elif "invalid_api_key" in error_msg.lower() or "authentication" in error_msg.lower():
                raise AnalysisError(
                    "Invalid OpenAI API key. Please check your OPENAI_API_KEY."
                )
            else:
                raise AnalysisError(f"Analysis failed: {error_msg}")
