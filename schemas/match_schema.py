from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import List

class MatchBase(BaseModel):
    round_number: int
    motion: str
    pro_team: str
    con_team: str

class MatchCreate(MatchBase):
    pass

class MatchResponse(MatchBase):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)