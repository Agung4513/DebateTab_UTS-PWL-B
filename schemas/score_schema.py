from pydantic import BaseModel, Field, ConfigDict

class ScoreBase(BaseModel):
    score_pro: int = Field(..., ge=60, le=80, description="Skor Tim Pro (60-80)")
    score_con: int = Field(..., ge=60, le=80, description="Skor Tim Kontra (60-80)")
    victory: str 

class ScoreCreate(ScoreBase):
    match_id: int

class ScoreResponse(ScoreBase):
    id: int
    match_id: int
    judge_id: int

    model_config = ConfigDict(from_attributes=True)