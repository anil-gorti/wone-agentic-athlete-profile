"""Profile content schema — output of Agent 3 (The Storyteller)."""

from __future__ import annotations

from enum import Enum
from typing import Any, Optional

from pydantic import BaseModel, Field


class ProfileStage(str, Enum):
    SKELETON = "skeleton"
    EMERGING = "emerging"
    ESTABLISHED = "established"
    RICH = "rich"


class StatBarItem(BaseModel):
    label: str
    value: str
    icon_hint: str


class Component(BaseModel):
    type: str
    priority: int
    data: dict[str, Any]
    narrative: Optional[str] = None


class ExcludedComponent(BaseModel):
    type: str
    reason: str


class ProfileContent(BaseModel):
    headline: str
    tagline: Optional[str] = None
    stat_bar: list[StatBarItem] = Field(..., min_length=3, max_length=5)
    components: list[Component]
    excluded_components: list[ExcludedComponent] = Field(default_factory=list)
    profile_stage: ProfileStage
    suggested_next_action: Optional[dict[str, str]] = None


class ProfileMeta(BaseModel):
    archetype_used: str
    tone_applied: str
    data_density: str
    components_count: int
    generation_notes: Optional[str] = None


class ProfileOutput(BaseModel):
    runner_id: str
    profile_content: ProfileContent
    meta: ProfileMeta
