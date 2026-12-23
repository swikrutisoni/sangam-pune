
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


@app.get("/venues/{venue_id}", response_model=VenueSchema)
def get_venue_by_id(venue_id: str, db: Session = Depends(get_db)):
    venue = db.query(Venue).filter(Venue.id == venue_id).first()

    if venue is None:
        raise HTTPException(
            status_code=404,
            detail="Venue not found"
        )

    return venue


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
