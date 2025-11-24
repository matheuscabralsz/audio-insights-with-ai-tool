# Audio Insights Tool - Implementation Plan

## Overview
Create a CLI tool called `audio-insights` that transcribes audio files using OpenAI's Whisper API and optionally analyzes the transcript using Claude API. The tool should be simple, fast, and practical for daily use.

## Tech Stack
- Python 3.10+
- OpenAI SDK (for Whisper transcription)
- Anthropic SDK (for Claude analysis - optional)
- Click (for CLI)
- python-dotenv (for environment variables)
- pyperclip (for clipboard support)

## Project Structure
```
audio-insights/
├── pyproject.toml          # Project metadata and dependencies (use Poetry or pip)
├── .env.example            # Example environment variables
├── README.md               # Usage documentation
└── src/
    └── audio_insights/
        ├── __init__.py
        ├── __main__.py     # Entry point for `python -m audio_insights`
        ├── cli.py          # Click CLI commands
        ├── transcriber.py  # OpenAI Whisper integration
        ├── analyzer.py     # Claude analysis integration
        └── config.py       # Configuration and env loading
```

## Environment Variables (.env)
```
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...  # Optional, for Claude analysis
DEFAULT_ANALYSIS_PROMPT="Provide a summary and key insights from this transcript"
```

## Features

### Core Features (MVP)
1. **Transcribe audio file** - Support mp3, mp4, mpeg, mpga, m4a, wav, webm
2. **Output options:**
    - Print to stdout (default)
    - Save to file (`--output transcript.txt`)
    - Copy to clipboard (`--copy`)
3. **Verbose mode** - Show progress and timing info

### Extended Features
4. **Claude analysis** - If `--analyze` flag is passed and ANTHROPIC_API_KEY exists:
    - Send transcript to Claude with a customizable prompt
    - Default prompt: summarize + extract key insights + action items
5. **Custom analysis prompt** - `--prompt "Extract all mentioned names and dates"`
6. **Language hint** - `--language pt` for better accuracy on non-English audio
7. **Timestamps** - `--timestamps` to include word-level timestamps

## CLI Interface
```bash
# Basic transcription
audio-insights transcribe audio.mp3

# Transcribe and copy to clipboard
audio-insights transcribe audio.mp3 --copy

# Transcribe and save to file
audio-insights transcribe audio.mp3 --output transcript.txt

# Transcribe with language hint (for Portuguese)
audio-insights transcribe audio.mp3 --language pt

# Transcribe and analyze with Claude
audio-insights transcribe audio.mp3 --analyze

# Transcribe and analyze with custom prompt
audio-insights transcribe audio.mp3 --analyze --prompt "List all action items and deadlines mentioned"

# Full example with all options
audio-insights transcribe meeting.mp3 --language pt --analyze --prompt "Summarize this meeting in bullet points" --output meeting_summary.txt --copy

# Show help
audio-insights --help
audio-insights transcribe --help
```

## Implementation Details

### config.py
- Load environment variables using python-dotenv
- Validate that OPENAI_API_KEY exists
- Provide sensible defaults
- Function to check if Claude analysis is available (ANTHROPIC_API_KEY exists)

### transcriber.py
```python
class Transcriber:
    def __init__(self, api_key: str):
        self.client = openai.OpenAI(api_key=api_key)
    
    def transcribe(
        self,
        file_path: str,
        language: str | None = None,
        timestamps: bool = False
    ) -> TranscriptionResult:
        # Validate file exists and format is supported
        # Call OpenAI Whisper API
        # Return structured result with text and optional timestamps
        pass
    
    def _validate_file(self, file_path: str) -> None:
        # Check file exists
        # Check file size (max 25MB for Whisper)
        # Check extension is supported
        pass
```

### analyzer.py
```python
class Analyzer:
    DEFAULT_PROMPT = """Analyze this transcript and provide:
1. A brief summary (2-3 sentences)
2. Key points and insights
3. Action items (if any)
4. Notable quotes or statements

Transcript:
{transcript}"""

    def __init__(self, api_key: str):
        self.client = anthropic.Anthropic(api_key=api_key)
    
    def analyze(
        self,
        transcript: str,
        prompt: str | None = None,
        model: str = "claude-sonnet-4-20250514"
    ) -> str:
        # Use custom prompt or default
        # Call Claude API
        # Return analysis text
        pass
```

### cli.py
- Use Click for CLI framework
- Main command group `audio-insights`
- Subcommand `transcribe` with all options
- Rich/colorful output for better UX (optional, use `rich` library)
- Progress spinner during API calls
- Error handling with helpful messages

### __main__.py
```python
from audio_insights.cli import cli

if __name__ == "__main__":
    cli()
```

## Error Handling
- File not found → Clear error message with path
- Unsupported format → List supported formats
- File too large (>25MB) → Suggest splitting or compressing
- API key missing → Instructions on how to set it
- API rate limit → Retry with exponential backoff (max 3 retries)
- Network error → Helpful message, suggest checking connection

## Installation
The tool should be installable via pip for easy global access:
```bash
# From project directory
pip install -e .

# Then use globally
audio-insights transcribe audio.mp3
```

Configure pyproject.toml with entry point:
```toml
[project.scripts]
audio-insights = "audio_insights.cli:cli"
```

## Testing Approach
- Unit tests for config loading
- Unit tests for file validation
- Integration test with a small audio sample (mock API for CI)
- Test CLI commands with Click's testing utilities

## Nice-to-Have (Future)
- Support for URLs (download and transcribe)
- Batch processing multiple files
- Watch mode for a directory
- Output as JSON for programmatic use
- MCP server wrapper for Claude Desktop integration

## Implementation Order
1. Set up project structure and pyproject.toml
2. Implement config.py with env loading
3. Implement transcriber.py with OpenAI integration
4. Implement basic CLI (transcribe command, stdout output)
5. Add --copy and --output options
6. Add --language option
7. Implement analyzer.py with Claude integration
8. Add --analyze and --prompt options
9. Polish error handling and user feedback
10. Write README with usage examples

## Example Usage After Implementation
```bash
# Quick transcription
$ audio-insights transcribe meeting.mp3
[Transcribing meeting.mp3...]
[Done in 12.3s]

John: Welcome everyone to the Q4 planning meeting...
Sarah: Thanks John. I wanted to discuss the roadmap...
...

# With analysis
$ audio-insights transcribe meeting.mp3 --analyze --copy
[Transcribing meeting.mp3...]
[Analyzing with Claude...]
[Copied to clipboard!]

## Summary
The Q4 planning meeting covered roadmap priorities and resource allocation...

## Key Points
- Product launch scheduled for December 15th
- Budget approved for 2 new hires
...

## Action Items
- [ ] John: Send updated timeline by Friday
- [ ] Sarah: Schedule follow-up with design team
...
```

---

Start by creating the project structure and implementing the core transcription feature. Then iterate to add analysis and polish.