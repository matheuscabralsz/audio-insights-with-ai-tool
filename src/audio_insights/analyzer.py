"""Claude-based transcript analysis."""

from typing import Optional

from anthropic import Anthropic


class AnalysisError(Exception):
    """Custom exception for analysis errors."""

    pass


class Analyzer:
    """Handles transcript analysis using Claude API."""

    DEFAULT_PROMPT = """Analyze this transcript and provide:
1. A brief summary (2-3 sentences)
2. Key points and insights
3. Action items (if any)
4. Notable quotes or statements

Transcript:
{transcript}"""

    def __init__(self, api_key: str):
        """Initialize analyzer with Anthropic API key.

        Args:
            api_key: Anthropic API key for authentication.
        """
        self.client = Anthropic(api_key=api_key)

    def analyze(
        self,
        transcript: str,
        prompt: Optional[str] = None,
        model: str = "claude-sonnet-4-20250514",
    ) -> str:
        """Analyze a transcript using Claude.

        Args:
            transcript: The transcript text to analyze.
            prompt: Custom prompt for analysis. If None, uses DEFAULT_PROMPT.
            model: Claude model to use for analysis.

        Returns:
            str: The analysis result from Claude.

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

            # Call Claude API
            response = self.client.messages.create(
                model=model,
                max_tokens=4096,
                messages=[{"role": "user", "content": full_prompt}],
            )

            # Extract text from response
            if response.content and len(response.content) > 0:
                return response.content[0].text
            else:
                raise AnalysisError("Empty response from Claude API")

        except Exception as e:
            error_msg = str(e)
            if "rate_limit" in error_msg.lower():
                raise AnalysisError(
                    "Anthropic API rate limit exceeded. Please try again in a moment."
                )
            elif "invalid_api_key" in error_msg.lower() or "authentication" in error_msg.lower():
                raise AnalysisError(
                    "Invalid Anthropic API key. Please check your ANTHROPIC_API_KEY."
                )
            else:
                raise AnalysisError(f"Analysis failed: {error_msg}")
