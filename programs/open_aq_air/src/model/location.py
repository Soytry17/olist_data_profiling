from pydantic import BaseModel, field_validator
from typing import Optional
class Country(BaseModel):
    code: str
    name: str

class Coordinates(BaseModel):
    latitude: float
    longitude: float

class Location(BaseModel):
    id: int
    name: str
    country: Country
    coordinates: Optional[Coordinates] = None
    timezone: Optional[str] = None
    isMobile: Optional[bool] = None
    isMonitor: Optional[bool] = None
    @field_validator("name")
    def validate_name(cls, value):
        if not value or not value.strip():
            raise ValueError("Name cannot be empty")
        return value
