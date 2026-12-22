
from sqlalchemy import Column, String, Float, Boolean, JSON, ForeignKey

from app.db.database import Base


class Venue(Base):
    __tablename__ = "venues"

    id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)

    area = Column(String, ForeignKey("areas.id"), nullable=False)

    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)

    category = Column(String, nullable=False)
    price_band = Column(String, nullable=False)
    average_cost = Column(Float, nullable=False)

    suits_large_groups = Column(Boolean, nullable=False)
    quality_score = Column(Float, nullable=False)
    noise_level = Column(String, nullable=False)

    tags = Column(JSON, nullable=False)
    opening_hours = Column(JSON, nullable=False)

    description = Column(String, nullable=False)
    source_url = Column(String, nullable=False)
    last_verified = Column(String, nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)

#- ForeignKey("areas.id"): Connects each venue to an existing area. For example, a cafe in Baner refers to the Baner area.
#- Boolean: Stores True or False, such as whether a venue suits large groups.
#- JSON: Stores flexible data such as tags and opening hours.
#- default=True: Makes a venue active by default if no value is provided.