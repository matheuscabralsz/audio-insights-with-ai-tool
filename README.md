# Audio Insights

A powerful CLI tool for transcribing audio files using OpenAI's Whisper API and optionally analyzing transcripts with OpenAI's GPT models.

## Features

- **Fast Transcription**: Transcribe audio files using OpenAI's Whisper API
- **AI Analysis**: Optionally analyze transcripts with OpenAI GPT models for summaries, insights, and action items
- **Multiple Output Options**: Print to stdout, save to file, or copy to clipboard
- **Language Support**: Hint language for better transcription accuracy
- **Rich CLI Experience**: Beautiful progress indicators and error messages
- **Flexible**: Combine options for powerful workflows

## Supported Audio Formats

mp3, mp4, mpeg, mpga, m4a, wav, webm

## Installation

### Prerequisites

- Python 3.10 or higher
- OpenAI API key (required for both transcription and analysis)

### Install from source

```bash
# Clone the repository
cd audio-insights-with-ai-tool

# Install the package in development mode
pip install -e .
```

### Configure API Keys

1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` and add your API key:
   ```bash
   OPENAI_API_KEY=sk-proj-...
   ```

Get your API key at: https://platform.openai.com/api-keys

## Usage

### Basic Transcription

Transcribe an audio file (automatically saved to `transcriptions/` folder):

```bash
audio-insights transcribe meeting.mp3
```

This will:
- Transcribe the audio using OpenAI Whisper
- Save the transcript to `transcriptions/meeting.txt`

### Save to Custom Location

You can also save to a custom file location using `--output`:

```bash
audio-insights transcribe meeting.mp3 --output my-custom-location/transcript.txt
```

### Copy to Clipboard

```bash
audio-insights transcribe meeting.mp3 --copy
```

### Language Hint

For better accuracy on non-English audio:

```bash
audio-insights transcribe meeting.mp3 --language pt
```

Language codes: `en` (English), `pt` (Portuguese), `es` (Spanish), `fr` (French), etc.

### AI Analysis

Analyze the transcript with OpenAI GPT (automatically saved to `analysis/` folder):

```bash
audio-insights transcribe meeting.mp3 --analyze
```

This will:
- Transcribe the audio and save to `transcriptions/meeting.txt`
- Analyze the transcript and save to `analysis/meeting_analysis.txt`

The default analysis provides:
1. Brief summary (2-3 sentences)
2. Key points and insights
3. Action items
4. Notable quotes

### Custom Analysis Prompt

Use a custom prompt for specific analysis needs:

```bash
audio-insights transcribe meeting.mp3 --analyze --prompt "List all action items and deadlines mentioned"
```

Use `{transcript}` as a placeholder in your prompt, or the transcript will be automatically appended.

### Verbose Mode

Show detailed progress and timing information:

```bash
audio-insights transcribe meeting.mp3 --verbose
```

### Combine Options

Chain multiple options together:

```bash
audio-insights transcribe meeting.mp3 \
  --language pt \
  --analyze \
  --prompt "Summarize this meeting in bullet points" \
  --output summary.txt \
  --copy \
  --verbose
```

## Command Reference

```
audio-insights transcribe [OPTIONS] FILE_PATH

Options:
  -o, --output PATH    Save to additional custom file location
  -c, --copy           Copy result to clipboard
  -l, --language CODE  Language code for better accuracy
  -a, --analyze        Analyze transcript with OpenAI GPT
  -p, --prompt TEXT    Custom analysis prompt
  -t, --timestamps     Include word-level timestamps
  -v, --verbose        Show detailed progress
  --help               Show help message

Output:
  - Transcripts are automatically saved to: transcriptions/<filename>.txt
  - Analyses are automatically saved to: analysis/<filename>_analysis.txt
```

## Examples

### Transcribe a Meeting

```bash
$ audio-insights transcribe team-meeting.mp3 --verbose
Transcribing team-meeting.mp3...
✓ Transcription completed in 8.2s
Detected language: en

John: Welcome everyone to today's standup...
Sarah: Thanks John. I wanted to discuss the roadmap...
...
```

### Analyze Interview

```bash
$ audio-insights transcribe interview.mp3 --analyze --output analysis.txt
✓ Transcription completed in 12.3s
✓ Analysis completed in 4.1s
✓ Saved to analysis.txt
```

### Extract Action Items

```bash
$ audio-insights transcribe planning.mp3 \
  --analyze \
  --prompt "Extract all action items with owners and deadlines" \
  --copy

## Transcript
[Full transcript here...]

## Analysis

Action Items:
- [ ] John: Send updated timeline by Friday, Nov 24
- [ ] Sarah: Schedule follow-up with design team by next Monday
- [ ] Mike: Review budget proposal and provide feedback by EOW
...

✓ Copied to clipboard
```

### Portuguese Audio

```bash
$ audio-insights transcribe reuniao.mp3 --language pt --analyze
✓ Transcription completed in 9.1s
Detected language: pt
✓ Analysis completed in 3.8s

## Transcript
João: Bem-vindos à reunião...
...
```

## Error Handling

The tool provides clear error messages for common issues:

- **File not found**: Checks if the file exists
- **Unsupported format**: Lists supported audio formats
- **File too large**: Maximum size is 25MB
- **Missing API key**: Instructions on how to set it up
- **Rate limits**: Suggests retrying later
- **Invalid API key**: Prompts to check credentials

## File Size Limit

Whisper API has a maximum file size of 25MB. If your file is larger, consider:
- Compressing the audio
- Splitting into smaller segments
- Converting to a more efficient format

## Tips

1. **Use language hints** for non-English audio to improve accuracy
2. **Combine --analyze with --copy** to quickly get insights into your clipboard
3. **Create custom prompts** for specific use cases (extract dates, names, technical terms)
4. **Use --verbose** when debugging or wanting to track timing
5. **Save to files** when processing multiple recordings to maintain records

## Troubleshooting

### "OPENAI_API_KEY is not set"

Make sure you have a `.env` file with your API key, or export it in your shell:

```bash
export OPENAI_API_KEY=sk-proj-...
```

### "Could not copy to clipboard"

The clipboard feature requires a graphical environment. It may not work in:
- SSH sessions
- Docker containers without display
- Headless servers

Use `--output` to save to a file instead.

## Development

### Project Structure

```
audio-insights-with-ai-tool/
├── pyproject.toml          # Project metadata and dependencies
├── .env.example            # Example environment variables
├── README.md               # This file
└── src/
    └── audio_insights/
        ├── __init__.py     # Package initialization
        ├── __main__.py     # Entry point for `python -m`
        ├── cli.py          # Click CLI commands
        ├── transcriber.py  # OpenAI Whisper integration
        ├── analyzer.py     # Claude analysis integration
        └── config.py       # Configuration and env loading
```

### Running Tests

```bash
# Install development dependencies
pip install -e ".[dev]"

# Run tests
pytest
```

### Running from Source

```bash
# Run as a module
python -m audio_insights transcribe audio.mp3

# Or use the installed command
audio-insights transcribe audio.mp3
```

## License

MIT

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
