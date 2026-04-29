from pydantic import BaseModel
from typing import Optional


class DogBase(BaseModel):
    name: str
    age: int
    breed: str
    gender: str
    size: str
    vaccinated: bool = False
    adopted: bool = False
    notes: Optional[str] = None


class DogCreate(DogBase):
    pass


class DogRead(DogBase):
    id: int

    class Config:
        from_attributes = True


