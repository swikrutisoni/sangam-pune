
from fastapi import FastAPI, HTTPException


from app.schemas.area import AreaSchema
from app.schemas.venue import VenueSchema
from app.schemas.plan import PlanSchema

from fastapi import Depends
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.db.dependencies import get_db
from app.models.area import Area
from app.models.venue import Venue

app = FastAPI(
    title="Sangam API",
    description="A fair-commute meetup planner for Pune",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to Sangam API!",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.get("/areas")
def get_areas(db: Session = Depends(get_db)):
    areas = db.query(Area).all()

    return {
        "total_areas": len(areas),
        "areas": areas
    }

@app.get("/areas/{area_id}", response_model=AreaSchema)
def get_area_by_id(area_id: str, db: Session = Depends(get_db)):
    area = db.query(Area).filter(Area.id == area_id).first()

    if area is None:
        raise HTTPException(
            status_code=404,
            detail="Area not found"
        )

    return area


@app.get("/venues")
def get_venues(db: Session = Depends(get_db)):
    venues = db.query(Venue).all()

    return {
        "total_venues": len(venues),
        "venues": venues
    }


@app.get("/venues")
def get_venues(
    area: str | None = None,
    category: str | None = None,
    price_band: str | None = None,
    suits_large_groups: bool | None = None,
    db: Session = Depends(get_db)
):
    query = db.query(Venue)

    if area:
        query = query.filter(Venue.area == area)

    if category:
        query = query.filter(Venue.category == category)

    if price_band:
        query = query.filter(Venue.price_band == price_band)

    if suits_large_groups is not None:
        query = query.filter(
            Venue.suits_large_groups == suits_large_groups
        )

    venues = query.all()

    return {
        "total_venues": len(venues),
        "venues": venues
    }


@app.post("/venues", response_model=VenueSchema, status_code=201)
def create_venue(
    venue_data: VenueSchema,
    db: Session = Depends(get_db)
):
    # Check whether this venue ID already exists
    existing_venue = db.query(Venue).filter(
        Venue.id == venue_data.id
    ).first()

    if existing_venue:
        raise HTTPException(
            status_code=409,
            detail="Venue already exists"
        )

    # Check whether the given area exists
    area = db.query(Area).filter(
        Area.id == venue_data.area
    ).first()

    if area is None:
        raise HTTPException(
            status_code=404,
            detail="Area not found"
        )

    # Create a new venue
    new_venue = Venue(**venue_data.model_dump())

    db.add(new_venue)
    db.commit()
    db.refresh(new_venue)

    return new_venue # We check whether the area exists because every venue must belong to a valid area already saved in our database.

#For example, if a venue belongs to Baner, baner must exist in the areas table. Otherwise, we don't save that venue.


@app.post("/plans/validate", response_model=PlanSchema)
def validate_plan(plan: PlanSchema):
    return plan

@app.get("/db-test")
def test_database(db: Session = Depends(get_db)):
    result = db.execute(text("SELECT 1"))

    return {
        "database": "connected",
        "result": result.scalar()
    }

#- Depends(get_db) asks FastAPI to provide a database session.
#- SELECT 1 sends a simple test query to PostgreSQL.
#- result.scalar() retrieves the returned value.
