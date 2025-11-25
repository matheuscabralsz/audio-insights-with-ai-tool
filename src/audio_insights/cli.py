"""CLI interface for audio insights."""

import sys
import time
from pathlib import Path
from typing import Optional

import click
import pyperclip
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn

from audio_insights.analyzer import AnalysisError, Analyzer
from audio_insights.config import config
from audio_insights.transcriber import Transcriber, TranscriptionError

console = Console()


@click.group()
@click.version_option(version="0.1.0")
def cli():
    """Audio Insights - Transcribe and analyze audio files using AI.

    Transcribe audio files with OpenAI Whisper and optionally analyze them with OpenAI GPT models.
    """
    pass


@cli.command()
@click.argument("file_path", type=click.Path(exists=True))
@click.option(
    "--output",
    "-o",
    type=click.Path(),
    help="Save transcript to file instead of printing to stdout.",
)
@click.option(
    "--copy",
    "-c",
    is_flag=True,
    help="Copy the result to clipboard.",
)
@click.option(
    "--language",
    "-l",
    type=str,
    help="Language code for better accuracy (e.g., 'en', 'pt', 'es').",
)
@click.option(
    "--analyze",
    "-a",
    is_flag=True,
    help="Analyze the transcript with OpenAI GPT.",
)
@click.option(
    "--prompt",
    "-p",
    type=str,
    help="Custom analysis prompt. Use {transcript} as placeholder or it will be appended.",
)
@click.option(
    "--timestamps",
    "-t",
    is_flag=True,
    help="Include word-level timestamps in transcription.",
)
@click.option(
    "--verbose",
    "-v",
    is_flag=True,
    help="Show detailed progress and timing information.",
)
def transcribe(
    file_path: str,
    output: Optional[str],
    copy: bool,
    language: Optional[str],
    analyze: bool,
    prompt: Optional[str],
    timestamps: bool,
    verbose: bool,
):
    """Transcribe an audio file using OpenAI Whisper.

    FILE_PATH: Path to the audio file to transcribe.

    Supported formats: mp3, mp4, mpeg, mpga, m4a, wav, webm
    """
    start_time = time.time()

    try:
        # Validate OpenAI API key
        config.validate_openai_key()

        # If prompt is provided without analyze flag, warn user
        if prompt and not analyze:
            console.print(
                "[yellow]Warning:[/yellow] --prompt requires --analyze flag. "
                "The prompt will be ignored.",
                style="yellow",
            )

        # Initialize transcriber
        transcriber = Transcriber(api_key=config.openai_api_key)

        # Transcribe audio
        if verbose:
            console.print(f"[cyan]Transcribing {file_path}...[/cyan]")

        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console,
            transient=True,
        ) as progress:
            progress.add_task(description="Transcribing audio...", total=None)
            result = transcriber.transcribe(
                file_path=file_path,
                language=language,
                timestamps=timestamps,
            )

        transcription_time = time.time() - start_time

        if verbose:
            console.print(f"[green]✓[/green] Transcription completed in {transcription_time:.1f}s")
            if result.language:
                console.print(f"[dim]Detected language: {result.language}[/dim]")

        # Create output directories
        transcriptions_dir = Path("transcriptions")
        analysis_dir = Path("analysis")
        transcriptions_dir.mkdir(exist_ok=True)
        analysis_dir.mkdir(exist_ok=True)

        # Generate base filename from input file
        input_file = Path(file_path)
        base_name = input_file.stem  # filename without extension

        # Save transcription to file
        transcript_file = transcriptions_dir / f"{base_name}.txt"
        transcript_file.write_text(result.text)

        if verbose:
            console.print(f"[green]✓[/green] Transcription saved to {transcript_file}")

        # Analyze with OpenAI if requested
        if analyze:
            analysis_start = time.time()

            if verbose:
                console.print("[cyan]Analyzing transcript with OpenAI...[/cyan]")

            analyzer = Analyzer(api_key=config.openai_api_key)

            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                console=console,
                transient=True,
            ) as progress:
                progress.add_task(description="Analyzing with OpenAI...", total=None)
                analysis_result = analyzer.analyze(
                    transcript=result.text,
                    prompt=prompt,
                )

            analysis_time = time.time() - analysis_start

            if verbose:
                console.print(f"[green]✓[/green] Analysis completed in {analysis_time:.1f}s")

            # Save analysis to file
            analysis_file = analysis_dir / f"{base_name}_analysis.txt"
            analysis_content = f"## Transcript\n\n{result.text}\n\n## Analysis\n\n{analysis_result}"
            analysis_file.write_text(analysis_content)

            if verbose:
                console.print(f"[green]✓[/green] Analysis saved to {analysis_file}")

        # Handle custom output if specified
        if output:
            # Save to custom file location
            output_path = Path(output)
            if analyze:
                output_path.write_text(analysis_content)
            else:
                output_path.write_text(result.text)
            console.print(f"[green]✓[/green] Also saved to {output}")

        # Print summary to stdout
        if not verbose:
            console.print(f"\n[green]✓[/green] Transcription saved to {transcript_file}")
            if analyze:
                console.print(f"[green]✓[/green] Analysis saved to {analysis_file}")

        # Copy to clipboard if requested
        if copy:
            try:
                if analyze:
                    pyperclip.copy(analysis_content)
                else:
                    pyperclip.copy(result.text)
                console.print("[green]✓[/green] Copied to clipboard")
            except Exception as e:
                console.print(f"[yellow]Warning:[/yellow] Could not copy to clipboard: {e}")

        # Show total time if verbose
        if verbose:
            total_time = time.time() - start_time
            console.print(f"[dim]Total time: {total_time:.1f}s[/dim]")

    except TranscriptionError as e:
        console.print(f"[red]Error:[/red] {e}", style="red")
        sys.exit(1)
    except AnalysisError as e:
        console.print(f"[red]Error:[/red] {e}", style="red")
        sys.exit(1)
    except ValueError as e:
        console.print(f"[red]Error:[/red] {e}", style="red")
        sys.exit(1)
    except KeyboardInterrupt:
        console.print("\n[yellow]Interrupted by user[/yellow]")
        sys.exit(130)
    except Exception as e:
        console.print(f"[red]Unexpected error:[/red] {e}", style="red")
        if verbose:
            import traceback
            console.print(traceback.format_exc())
        sys.exit(1)


if __name__ == "__main__":
    cli()
