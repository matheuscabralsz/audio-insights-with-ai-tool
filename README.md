# Audio Insights

Transcribe and analyze audio files using OpenAI's Whisper and GPT.

## Installation

```bash
pip install -e .
```

## Setup

1. Create `.env` file:
```bash
cp .env.example .env
```

2. Add your OpenAI API key to `.env`:
```
OPENAI_API_KEY=sk-proj-your-key-here
```

## Usage

```bash
# Transcribe audio (saves to transcriptions/filename.txt)
audio-insights transcribe audio/meeting.mp3

# Transcribe + analyze (saves to transcriptions/ and analysis/)
audio-insights transcribe audio/meeting.mp3 --analyze

# With custom prompt
audio-insights transcribe audio/meeting.mp3 --analyze --prompt "Extract action items and deadlines"

# With language hint
audio-insights transcribe audio/interview.mp3 --language pt

# Copy to clipboard
audio-insights transcribe audio/meeting.mp3 --copy
```

## Options

- `-a, --analyze` - Analyze transcript with GPT
- `-p, --prompt` - Custom analysis prompt
- `-l, --language` - Language code (en, pt, es, fr, etc.)
- `-c, --copy` - Copy to clipboard
- `-o, --output` - Save to additional custom location
- `-v, --verbose` - Show detailed progress

## Output

- Transcripts: `transcriptions/<filename>.txt`
- Analyses: `analysis/<filename>_analysis.txt`

## Supported Formats

mp3, mp4, mpeg, mpga, m4a, wav, webm (max 25MB)
