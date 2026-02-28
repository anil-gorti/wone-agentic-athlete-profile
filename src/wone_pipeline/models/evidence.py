"""Evidence brief schema — output of Agent 1 (The Detective), input to Agent 2."""

from __future__ import annotations

from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class DataDensity(str, Enum):
    SPARSE = "sparse"
    MODERATE = "moderate"
    RICH = "rich"


class Confidence(str, Enum):
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"


class GapSeverity(str, Enum):
    MINOR = "minor"
    NOTABLE = "notable"
    SIGNIFICANT = "significant"


class Gap(BaseModel):
    type: str = Field(..., description="temporal_gap | missing_distance | missing_time | inconsistent_data")
    description: str
    severity: GapSeverity


class DateRange(BaseModel):
    earliest: Optional[str] = Field(None, description="YYYY-MM-DD or null")
    latest: Optional[str] = Field(None, description="YYYY-MM-DD or null")


class DistanceProfile(BaseModel):
    distances_attempted: list[str]
    most_frequent_distance: Optional[str] = None
    distance_progression: Optional[str] = None
    confidence: Confidence


class PerformanceProfile(BaseModel):
    has_enough_data_for_trends: bool
    best_known_times: dict[str, str] = Field(default_factory=dict)
    trend_direction: str = Field(..., description="improving | stable | declining | insufficient_data")
    confidence: Confidence


class ConsistencyProfile(BaseModel):
    races_per_year: dict[str, int] = Field(default_factory=dict)
    active_months_pattern: Optional[str] = None
    longest_gap_days: Optional[int] = None
    confidence: Confidence


class SocialProfile(BaseModel):
    club_tenure_months: Optional[int] = None
    known_roles: list[str] = Field(default_factory=list)
    repeat_events: list[str] = Field(default_factory=list)
    confidence: Confidence


class EvidenceBrief(BaseModel):
    data_density: DataDensity
    total_verified_races: int
    total_self_reported_races: int
    date_range_of_known_activity: DateRange
    gaps_detected: list[Gap] = Field(default_factory=list)
    distance_profile: DistanceProfile
    performance_profile: PerformanceProfile
    consistency_profile: ConsistencyProfile
    social_profile: SocialProfile
    raw_observations: list[str] = Field(default_factory=list)


class EvidenceBriefOutput(BaseModel):
    runner_id: str
    evidence_brief: EvidenceBrief
