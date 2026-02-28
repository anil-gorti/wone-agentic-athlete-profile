"""Tests for Pydantic models."""

import pytest
from pydantic import ValidationError

from wone_pipeline.models.input import DataSource, RaceResult, RunnerInput


def test_runner_input_valid_minimal():
    runner = RunnerInput.model_validate({"runner_id": "r1", "basic_info": {"name": "Test"}})
    assert runner.runner_id == "r1"


def test_runner_input_missing_basic_info():
    with pytest.raises(ValidationError):
        RunnerInput.model_validate({"runner_id": "r2"})


def test_race_result_defaults():
    rr = RaceResult.model_validate({"event_name": "Club Run"})
    assert rr.source == DataSource.OTHER
