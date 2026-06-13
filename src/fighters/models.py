from fastapi.params import Header
from pydantic import BaseModel

class FighterModel(BaseModel):
    id: int
    name: str
    weightClass: str
    country: str

class AddFighter(BaseModel):
    name: str
    country: str
    weightClass: str

class UpdateFighter(BaseModel):
    name: str
    country: str
    weightClass: str