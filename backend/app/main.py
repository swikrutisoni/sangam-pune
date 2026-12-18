from fastapi import FastAPI, HTTPException
from app.services.data_service import get_all_areas, get_all_venues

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
def get_areas():
    areas = get_all_areas()

    return {
        "total_areas": len(areas),
        "areas": areas
    }
@app.get("/areas/{area_id}")
def get_area_by_id(area_id: str):
    areas = get_all_areas()

    for area in areas:
        if area["id"] == area_id:
            return area

    raise HTTPException(
        status_code=404,
        detail="Area not found"
    )

@app.get("/venues")
def get_venues():
    venues = get_all_venues()

    return {
        "total_venues": len(venues),
        "venues": venues
    }




@app.get("/venues/{venue_id}")
def get_venue_by_id(venue_id: str):
    venues = get_all_venues()

    for venue in venues:
        if venue["id"] == venue_id:
            return venue

    raise HTTPException(
        status_code=404,
        detail="Venue not found"
    )


