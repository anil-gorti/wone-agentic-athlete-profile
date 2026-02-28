# WONE Agentic Athlete Profile

Three-agent LLM pipeline:
- Agent 1 (Detective): raw runner data → evidence brief
- Agent 2 (Pattern Reader): evidence brief → archetype classification
- Agent 3 (Storyteller): evidence + classification → renderable profile JSON

## Install

```bash
pip install -e .
```

## Configure

Copy `.env.example` to `.env` and set at least one provider key.

## Run

Validate input:

```bash
wone-pipeline validate examples/sample_runners.json
```

Run full pipeline on a single runner object (the sample file is an array):

```bash
jq '.[0]' examples/sample_runners.json > runner.json
wone-pipeline run runner.json --model gpt-4o
```

Run tests:

```bash
pytest -q
```
