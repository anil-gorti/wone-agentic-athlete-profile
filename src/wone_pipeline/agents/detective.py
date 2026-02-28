"""Agent 1: The Detective — Raw data → Evidence brief."""

import json

import litellm

from wone_pipeline.models.evidence import EvidenceBriefOutput
from wone_pipeline.models.input import RunnerInput
from wone_pipeline.prompts.detective import SYSTEM_PROMPT


def run_detective(
    runner_input: RunnerInput,
    model: str = "gpt-4o",
    temperature: float = 0.1,
) -> EvidenceBriefOutput:
    user_message = f"""Analyze the following runner data and produce an evidence brief.

Runner Data:
{runner_input.model_dump_json(indent=2)}"""

    response = litellm.completion(
        model=model,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_message},
        ],
        temperature=temperature,
        response_format={"type": "json_object"},
    )

    content = response.choices[0].message.content
    if not content:
        raise ValueError("LLM returned empty response")

    try:
        return EvidenceBriefOutput.model_validate(json.loads(content))
    except Exception as e:
        raise ValueError(f"Failed to parse Detective output: {e}\n\nRaw output:\n{content}")
