#!/usr/bin/env python3

import json
from pathlib import Path

from wone_pipeline.models.input import RunnerInput
from wone_pipeline.pipeline import Pipeline


def main() -> None:
    runners = json.loads((Path(__file__).parent / "sample_runners.json").read_text())
    pipeline = Pipeline(model="gpt-4o")

    for r in runners:
        runner = RunnerInput.model_validate(r)
        print("-" * 80)
        print(runner.runner_id, runner.basic_info.name)
        try:
            _, classification, profile = pipeline.run(runner)
            print("Archetype:", classification.classification.primary_archetype.value)
            print("Headline:", profile.profile_content.headline)
        except Exception as e:
            print("Error:", e)


if __name__ == "__main__":
    main()
