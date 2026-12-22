
from sqlalchemy import Column, String, Float

from app.db.database import Base


class Area(Base):
    __tablename__ = "areas"

    id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)
    corridor = Column(String, nullable=False)
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
    center_landmark = Column(String, nullable=True)

    #- area.py defines the structure of the areas table.
#- SQLAlchemy connects this structure to PostgreSQL through Base.
#- Python successfully imports the model.
