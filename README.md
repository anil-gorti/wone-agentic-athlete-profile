# Agentic Athlete Profile

> A multi-agent LLM pipeline that transforms raw runner data into a structured, renderable athlete profile.

[![Python](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org/) [![LiteLLM](https://img.shields.io/badge/LiteLLM-multi--provider-green)](https://github.com/BerriAI/litellm) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## Overview

This project demonstrates a **three-agent orchestration pattern** for AI-powered profile generation. Given raw athlete data (race history, training volume, goals), three specialised LLM agents work in sequence to produce a rich, structured profile — ready to render in any app or dashboard.

Built with [LiteLLM](https://github.com/BerriAI/litellm), so it works with **OpenAI, Anthropic, or any supported provider** — swap models with a single flag.

**Why this pattern matters:** Each agent has a narrow, well-defined responsibility and a typed Pydantic schema for its output. This makes the pipeline testable, observable, and easy to extend — exactly the design principles that matter in production AI systems.

---

## Architecture

The pipeline chains three agents in sequence:

| Agent | Role | Input → Output |
|---|---|---|
| **Agent 1 — Detective** | Extracts factual signals from raw runner data | `RunnerInput` → `EvidenceBrief` |
| **Agent 2 — Pattern Reader** | Classifies the runner into an archetype | `EvidenceBrief` → `ClassificationOutput` |
| **Agent 3 — Storyteller** | Assembles a human-readable profile JSON | `EvidenceBrief` + `ClassificationOutput` → `ProfileOutput` |

```
RunnerInput
    │
    ▼
┌─────────────┐
│  Detective  │  ← "What are the facts?"
└──────┬──────┘
       │ EvidenceBrief
       ▼
┌──────────────────┐
│  Pattern Reader  │  ← "What type of runner is this?"
└────────┬─────────┘
         │ ClassificationOutput
         ▼
┌──────────────────────────────┐
│  Storyteller                 │  ← "Tell the athlete's story."
└──────────────┬───────────────┘
               │ ProfileOutput (JSON)
               ▼
         Athlete Profile
```

Each agent's output is **cached to disk** by default, so re-running the pipeline on the same input is fast and cheap.

---

## Project Structure

```
src/athlete_pipeline/
    agents/         # Detective, Pattern Reader, Storyteller
    models/         # Pydantic schemas (input, evidence, classification, profile)
    prompts/        # Prompt templates for each agent
    cache.py        # Disk-based JSON cache
    pipeline.py     # Orchestrator — chains the three agents
    cli.py          # Click CLI entry-point
examples/
    sample_runners.json   # Sample input array to try the pipeline
tests/
```

---

## Requirements

- Python >= 3.10
- At least one LLM provider API key (OpenAI or Anthropic)

---

## Install

```bash
pip install -e .
```

For development (includes `pytest`):

```bash
pip install -e ".[dev]"
```

---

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
ATHLETE_PIPELINE_DEFAULT_MODEL=gpt-4o
ATHLETE_PIPELINE_CACHE_DIR=.athlete-cache
```

The model can also be set per-run via the `--model` flag.

---

## Input Schema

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

---

## Run

**Validate input schema:**

```bash
athlete-pipeline validate examples/sample_runners.json
```

**Run the full pipeline on a single runner** (the sample file is an array — use `jq` to extract one):

```bash
jq '.[0]' examples/sample_runners.json > runner.json
athlete-pipeline run runner.json --model gpt-4o
```

**Save output to a file:**

```bash
athlete-pipeline run runner.json --model gpt-4o -o profile.json
```

**Print intermediate agent outputs:**

```bash
athlete-pipeline run runner.json --model gpt-4o --verbose
```

**Force re-run, bypassing cache:**

```bash
athlete-pipeline run runner.json --skip-cache
```

**Disable caching entirely:**

```bash
athlete-pipeline run runner.json --no-cache
```

**Clear the cache:**

```bash
athlete-pipeline clear-cache
```

---

## CLI Reference

```
athlete-pipeline run [OPTIONS] INPUT_FILE

Options:
  --model TEXT        LLM model (e.g. gpt-4o, claude-sonnet-4-20250514)
  --cache-dir TEXT    Cache directory [default: .athlete-cache]
  --no-cache          Disable caching
  --skip-cache        Force re-run even if cached
  -o, --output PATH   Output file (default: stdout)
  -v, --verbose       Print intermediate agent outputs
```

---

## Run Tests

```bash
pytest -q
```

---

## Dependencies

| Package | Purpose |
|---|---|
| `litellm` | Unified LLM API (OpenAI, Anthropic, etc.) |
| `pydantic` | Schema validation for all agent I/O |
| `click` | CLI framework |
| `python-dotenv` | `.env` file loading |

---

## Design Decisions & What I Learned

- **Typed schemas between every agent hop** — Using Pydantic models as contract boundaries makes each agent independently testable and forces you to think clearly about what each step actually needs.
- **Disk caching at the agent level** — LLM calls are expensive. Caching by input hash means you can iterate on downstream agents without re-running (and re-paying for) upstream ones.
- **LiteLLM for provider abstraction** — Swapping from OpenAI to Anthropic (or any other provider) is a one-line change. No vendor lock-in.
- **The Detective / Pattern Reader / Storyteller framing** — Naming agents by cognitive role rather than technical function made prompt engineering significantly easier and the prompts more reliable.

---

## Extending This Pipeline

This pattern is intentionally generic. You can adapt it to any domain where you need to:
1. **Extract structured facts** from messy raw input (Detective)
2. **Classify or segment** based on patterns in those facts (Pattern Reader)
3. **Generate a rich, human-readable output** from the structured evidence (Storyteller)

Examples: talent profiles, product recommendation cards, medical intake summaries, customer journey narratives.

---

## License

MIT
