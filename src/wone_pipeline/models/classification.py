"""Classification schema — output of Agent 2 (The Pattern Reader), input to Agent 3."""

from __future__ import annotations

from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class Confidence(str, Enum):
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"


class Archetype(str, Enum):
    PROGRESSION_CHASER = "THE PROGRESSION CHASER"
    CIRCUIT_REGULAR = "THE CIRCUIT REGULAR"
    SUNDAY_FAITHFUL = "THE SUNDAY FAITHFUL"
    COMEBACK_RUNNER = "THE COMEBACK RUNNER"
    LATE_BLOOMER = "THE LATE BLOOMER"
    DISTANCE_MIGRATOR = "THE DISTANCE MIGRATOR"
    PODIUM_HUNTER = "THE PODIUM HUNTER"
    FESTIVAL_RUNNER = "THE FESTIVAL RUNNER"
    ORGANIZER_ATHLETE = "THE ORGANIZER-ATHLETE"
    QUIET_GRINDER = "THE QUIET GRINDER"
    UNCLASSIFIED = "UNCLASSIFIED"


class SecondaryArchetype(BaseModel):
    archetype: Archetype
    confidence: Confidence
    evidence: list[str]


class RejectedArchetype(BaseModel):
    archetype: Archetype
    reason_rejected: str


class Classification(BaseModel):
    primary_archetype: Archetype
    primary_confidence: Confidence
    primary_evidence: list[str]
    secondary_archetypes: list[SecondaryArchetype] = Field(default_factory=list, max_length=2)
    rejected_archetypes_considered: list[RejectedArchetype] = Field(default_factory=list)
    data_gaps_affecting_classification: list[str] = Field(default_factory=list)
    classification_narrative: str


class ProfileGenerationHints(BaseModel):
    hero_metric: str
    story_tension: Optional[str] = None
    avoid_topics: list[str] = Field(default_factory=list)
    suggested_tone: str


class ClassificationOutput(BaseModel):
    runner_id: str
    classification: Classification
    profile_generation_hints: ProfileGenerationHints
