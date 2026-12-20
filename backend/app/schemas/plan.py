from datetime import date, time
from pydantic import BaseModel
from app.schemas.participant import ParticipantSchema


class PlanSchema(BaseModel):
    title: str
    activity_type: str
    budget_per_person: float
    meetup_date: date
    meetup_time: time
    participants: list[ParticipantSchema]