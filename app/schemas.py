from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class PlayerCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50)


class PlayerRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    username: str
    created_at: datetime


class ScoreCreate(BaseModel):
    player_id: int
    value: int = Field(ge=0)


class ScoreRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    player_id: int
    value: int
    created_at: datetime


class LeaderboardEntry(BaseModel):
    rank: int
    player_id: int
    username: str
    total_score: int


class LeaderboardResponse(BaseModel):
    entries: list[LeaderboardEntry]
