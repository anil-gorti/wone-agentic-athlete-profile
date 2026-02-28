"""Agent 2: The Pattern Reader — Evidence brief → Classification."""

import json

import litellm

from wone_pipeline.models.classification import ClassificationOutput
from wone_pipeline.models.evidence import EvidenceBriefOutput
from wone_pipeline.prompts.pattern_reader import SYSTEM_PROMPT


def run_pattern_reader(
    evidence: EvidenceBriefOutput,
    model: str = "gpt-4o",
    temperature: float = 0.2,
) -> ClassificationOutput:
    user_message = f"""Classify the following runner based on their evidence brief.

Evidence Brief:
{evidence.model_dump_json(indent=2)}"""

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
        return ClassificationOutput.model_validate(json.loads(content))
    except Exception as e:
        raise ValueError(f"Failed to parse Pattern Reader output: {e}\n\nRaw output:\n{content}")
