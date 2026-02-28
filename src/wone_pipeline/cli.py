"""CLI for the WONE runner profile pipeline."""

import json
import os

import click
from dotenv import load_dotenv

from wone_pipeline.models.input import RunnerInput
from wone_pipeline.pipeline import Pipeline

load_dotenv()


@click.group()
def cli() -> None:
    """WONE Runner Profile Pipeline — Generate runner profiles from raw data."""


@cli.command()
@click.argument("input_file", type=click.Path(exists=True))
@click.option(
    "--model",
    default=lambda: os.getenv("WONE_DEFAULT_MODEL", "gpt-4o"),
    help="LLM model to use (e.g., gpt-4o, claude-sonnet-4-20250514)",
)
@click.option(
    "--cache-dir",
    default=lambda: os.getenv("WONE_CACHE_DIR", ".wone-cache"),
    help="Cache directory",
)
@click.option("--no-cache", is_flag=True, help="Disable caching")
@click.option("--skip-cache", is_flag=True, help="Force re-run even if cached")
@click.option("--output", "-o", type=click.Path(), help="Output file (default: stdout)")
@click.option("--verbose", "-v", is_flag=True, help="Print intermediate outputs")
def run(input_file, model, cache_dir, no_cache, skip_cache, output, verbose) -> None:
    with open(input_file, "r") as f:
        input_data = json.load(f)

    runner_input = RunnerInput.model_validate(input_data)

    pipeline = Pipeline(model=model, cache_dir=cache_dir, use_cache=not no_cache)
    evidence, classification, profile = pipeline.run(runner_input, skip_cache=skip_cache)

    if verbose:
        click.echo(json.dumps({"evidence": evidence.model_dump(), "classification": classification.model_dump()}, indent=2))

    out = json.dumps(profile.model_dump(), indent=2)
    if output:
        with open(output, "w") as f:
            f.write(out)
    else:
        click.echo(out)


@cli.command()
@click.option(
    "--cache-dir",
    default=lambda: os.getenv("WONE_CACHE_DIR", ".wone-cache"),
    help="Cache directory",
)
def clear_cache(cache_dir) -> None:
    pipeline = Pipeline(cache_dir=cache_dir, use_cache=True)
    count = pipeline.clear_cache()
    click.echo(f"Cleared {count} cache files from {cache_dir}")


@cli.command()
@click.argument("input_file", type=click.Path(exists=True))
def validate(input_file) -> None:
    with open(input_file, "r") as f:
        input_data = json.load(f)

    runner_input = RunnerInput.model_validate(input_data)
    click.echo(f"✓ Valid RunnerInput schema (runner_id={runner_input.runner_id})")


if __name__ == "__main__":
    cli()
