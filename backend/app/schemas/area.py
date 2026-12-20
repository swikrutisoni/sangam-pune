from pydantic import BaseModel


class AreaSchema(BaseModel):
    id: str
    name: str
    corridor: str
    latitude: float | None = None
    longitude: float | None = None
    center_landmark: str | None = None