from pydantic import BaseModel
from typing import Literal


class ParticipantSchema(BaseModel):
    name: str
    area_id: str
    transport_mode: Literal[
        "two_wheeler",
        "car",
        "auto_cab",
        "walking"
    ]