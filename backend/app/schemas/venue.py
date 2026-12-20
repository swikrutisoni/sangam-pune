from pydantic import BaseModel
from typing import Optional


class VenueSchema(BaseModel):
    id: str
    name: str
    area: str
    latitude: float
    longitude: float
    category: str
    price_band: str
    average_cost: float
    suits_large_groups: bool
    quality_score: float
    noise_level: str
    tags: list[str]
    opening_hours: dict
    description: str
    source_url: str
    last_verified: Optional[str] = None
    is_active: bool = True