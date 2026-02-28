"""Runner input schema — raw runner data fed into Agent 1 (The Detective)."""

from __future__ import annotations

from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class DataSource(str, Enum):
    TIMING_VENDOR = "timing_vendor"
    SELF_REPORTED = "self_reported"
    CLUB_RECORD = "club_record"
    STRAVA = "strava"
    OTHER = "other"


class CoachingStatus(str, Enum):
    COACHED = "coached"
    SELF_TRAINED = "self-trained"
    GROUP_TRAINING = "group_training"
    UNKNOWN = "unknown"


class BasicInfo(BaseModel):
    name: str
    age: Optional[int] = None
    gender: Optional[str] = None
    city: Optional[str] = None
    club_name: Optional[str] = None
    club_join_date: Optional[str] = Field(None, description="YYYY-MM")
    self_reported_running_since: Optional[str] = Field(None, description="YYYY")


class RaceResult(BaseModel):
    event_name: str
    date: Optional[str] = Field(None, description="YYYY-MM-DD or approximate")
    distance: Optional[str] = None
    finish_time: Optional[str] = None
    category_rank: Optional[int] = None
    overall_rank: Optional[int] = None
    total_participants: Optional[int] = None
    source: DataSource = DataSource.OTHER
    notes: Optional[str] = None


class ExternalData(BaseModel):
    strava_connected: bool = False
    monthly_volume_km: Optional[float] = None
    recent_activity_types: list[str] = Field(default_factory=list)
    other_platforms: list[str] = Field(default_factory=list)


class SelfReported(BaseModel):
    favorite_distance: Optional[str] = None
    goals: Optional[str] = None
    injuries_mentioned: Optional[str] = None
    other_sports: list[str] = Field(default_factory=list)
    coaching_status: CoachingStatus = CoachingStatus.UNKNOWN


class RunnerInput(BaseModel):
    runner_id: str
    basic_info: BasicInfo
    race_results: list[RaceResult] = Field(default_factory=list)
    external_data: ExternalData = Field(default_factory=ExternalData)
    self_reported: SelfReported = Field(default_factory=SelfReported)
