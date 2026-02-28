# WONE Agentic Athlete Profile

A three-agent LLM pipeline that transforms raw runner data into a structured, renderable athlete profile. Built with [LiteLLM](https://github.com/BerriAI/litellm), so it works with OpenAI, Anthropic, and any other supported provider.

## How it works

The pipeline chains three specialised agents in sequence:

| Agent | Role | Input → Output |
|---|---|---|
| **Agent 1 — Detective** | Extracts factual signals from raw runner data | `RunnerInput` → `EvidenceBrief` |
| **Agent 2 — Pattern Reader** | Classifies the runner into an archetype | `EvidenceBrief` → `ClassificationOutput` |
| **Agent 3 — Storyteller** | Assembles a human-readable profile JSON | `EvidenceBrief` + `ClassificationOutput` → `ProfileOutput` |

Each agent's output is cached to disk by default, so re-running the pipeline on the same input is fast and cheap.

## Project structure

```
src/wone_pipeline/
  agents/          # Detective, Pattern Reader, Storyteller
  models/          # Pydantic schemas (input, evidence, classification, profile)
  prompts/         # Prompt templates for each agent
  cache.py         # Disk-based JSON cache
  pipeline.py      # Orchestrator — chains the three agents
  cli.py           # Click CLI entry-point
examples/
  sample_runners.json   # Sample input array to try the pipeline
tests/
```

## Requirements

- Python >= 3.10
- At least one LLM provider API key (OpenAI or Anthropic)

## Install

```bash
pip install -e .
```

For development (includes `pytest`):

```bash
pip install -e ".[dev]"
```

## Configure

Copy `.env.example` to `.env` and fill in at least one provider key:

```bash
cp .env.example .env
```

```ini
# .env
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...

# Optional overrides
WONE_DEFAULT_MODEL=gpt-4o
WONE_CACHE_DIR=.wone-cache
```

The model can also be set per-run via the `--model` flag.

## Input schema

The pipeline accepts a single `RunnerInput` JSON object. Key fields:

```json
{
  "runner_id": "r001",
  "basic_info": {
    "name": "Jane Doe",
    "age": 32,
    "gender": "F",
    "city": "Bengaluru",
    "club_name": "Namma Runners"
  },
  "race_results": [
    {
      "event_name": "TCS World 10K",
      "date": "2025-05-18",
      "distance": "10K",
      "finish_time": "52:14",
      "category_rank": 12,
      "source": "timing_vendor"
    }
  ],
  "external_data": {
    "strava_connected": true,
    "monthly_volume_km": 120
  },
  "self_reported": {
    "favorite_distance": "half marathon",
    "goals": "sub-2h half marathon",
    "coaching_status": "self-trained"
  }
}
```

See `examples/sample_runners.json` for a full example array.

## Run

**Validate input schema:**

```bash
wone-pipeline validate examples/sample_runners.json
```

**Run the full pipeline on a single runner** (the sample file is an array — use `jq` to extract one):

```bash
jq '.[0]' examples/sample_runners.json > runner.json
wone-pipeline run runner.json --model gpt-4o
```

**Save output to a file:**

```bash
wone-pipeline run runner.json --model gpt-4o -o profile.json
```

**Print intermediate agent outputs:**

```bash
wone-pipeline run runner.json --model gpt-4o --verbose
```

**Force re-run, bypassing cache:**

```bash
wone-pipeline run runner.json --skip-cache
```

**Disable caching entirely:**

```bash
wone-pipeline run runner.json --no-cache
```

**Clear the cache:**

```bash
wone-pipeline clear-cache
```

### CLI reference

```
wone-pipeline run [OPTIONS] INPUT_FILE

  Options:
    --model TEXT        LLM model (e.g. gpt-4o, claude-sonnet-4-20250514)
    --cache-dir TEXT    Cache directory  [default: .wone-cache]
    --no-cache          Disable caching
    --skip-cache        Force re-run even if cached
    -o, --output PATH   Output file (default: stdout)
    -v, --verbose       Print intermediate agent outputs
```

## Run tests

```bash
pytest -q
```

## Dependencies

| Package | Purpose |
|---|---|
| `litellm` | Unified LLM API (OpenAI, Anthropic, etc.) |
| `pydantic` | Schema validation for all agent I/O |
| `click` | CLI framework |
| `python-dotenv` | `.env` file loading |
