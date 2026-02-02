from pydantic import BaseModel

class TrialCreate(BaseModel):
    name: str
    phase: str
    sponsor: str

class TrialResponse(TrialCreate):
    id: int

    class Config:
        orm_mode = True
