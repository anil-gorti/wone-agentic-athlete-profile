"""Agent 3: The Storyteller — Evidence + Classification → Profile content."""

import json

import litellm

from wone_pipeline.models.classification import ClassificationOutput
from wone_pipeline.models.evidence import EvidenceBriefOutput
from wone_pipeline.models.profile import ProfileOutput
from wone_pipeline.prompts.storyteller import SYSTEM_PROMPT


def run_storyteller(
    evidence: EvidenceBriefOutput,
    classification: ClassificationOutput,
    model: str = "gpt-4o",
    temperature: float = 0.3,
) -> ProfileOutput:
    user_message = f"""Generate profile content for the following runner.

Evidence Brief:
{evidence.model_dump_json(indent=2)}

Classification:
{classification.model_dump_json(indent=2)}"""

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
        return ProfileOutput.model_validate(json.loads(content))
    except Exception as e:
        raise ValueError(f"Failed to parse Storyteller output: {e}\n\nRaw output:\n{content}")
