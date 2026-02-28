"""Pipeline orchestrator — chains the three agents with caching support."""

from wone_pipeline.agents.detective import run_detective
from wone_pipeline.agents.pattern_reader import run_pattern_reader
from wone_pipeline.agents.storyteller import run_storyteller
from wone_pipeline.cache import Cache
from wone_pipeline.models.classification import ClassificationOutput
from wone_pipeline.models.evidence import EvidenceBriefOutput
from wone_pipeline.models.input import RunnerInput
from wone_pipeline.models.profile import ProfileOutput


class Pipeline:
    """Orchestrates the three-agent pipeline with caching."""

    def __init__(
        self,
        model: str = "gpt-4o",
        cache_dir: str = ".wone-cache",
        use_cache: bool = True,
    ):
        self.model = model
        self.cache = Cache(cache_dir) if use_cache else None

    def _cache_key(self, prefix: str, data: str) -> str:
        return f"{prefix}:{self.model}:{data}"

    def run(
        self,
        runner_input: RunnerInput,
        skip_cache: bool = False,
    ) -> tuple[EvidenceBriefOutput, ClassificationOutput, ProfileOutput]:
        input_key = runner_input.model_dump_json(sort_keys=True)
        cache_key_1 = self._cache_key("agent1", input_key)

        if not skip_cache and self.cache:
            cached = self.cache.get(cache_key_1)
            if cached:
                evidence = EvidenceBriefOutput.model_validate(cached)
            else:
                evidence = run_detective(runner_input, model=self.model)
                self.cache.set(cache_key_1, evidence.model_dump())
        else:
            evidence = run_detective(runner_input, model=self.model)
            if self.cache:
                self.cache.set(cache_key_1, evidence.model_dump())

        evidence_key = evidence.model_dump_json(sort_keys=True)
        cache_key_2 = self._cache_key("agent2", evidence_key)

        if not skip_cache and self.cache:
            cached = self.cache.get(cache_key_2)
            if cached:
                classification = ClassificationOutput.model_validate(cached)
            else:
                classification = run_pattern_reader(evidence, model=self.model)
                self.cache.set(cache_key_2, classification.model_dump())
        else:
            classification = run_pattern_reader(evidence, model=self.model)
            if self.cache:
                self.cache.set(cache_key_2, classification.model_dump())

        storyteller_input_key = evidence_key + classification.model_dump_json(sort_keys=True)
        cache_key_3 = self._cache_key("agent3", storyteller_input_key)

        if not skip_cache and self.cache:
            cached = self.cache.get(cache_key_3)
            if cached:
                profile = ProfileOutput.model_validate(cached)
            else:
                profile = run_storyteller(evidence, classification, model=self.model)
                self.cache.set(cache_key_3, profile.model_dump())
        else:
            profile = run_storyteller(evidence, classification, model=self.model)
            if self.cache:
                self.cache.set(cache_key_3, profile.model_dump())

        return evidence, classification, profile

    def clear_cache(self) -> int:
        if not self.cache:
            return 0
        return self.cache.clear()
