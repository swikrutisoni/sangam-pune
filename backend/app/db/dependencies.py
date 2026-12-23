#First, let's understand what this does.

#Whenever FastAPI receives a request that needs the database:
#1. It opens a database connection (session).
#2. The API uses that session to read or update data.
#3. Once the request finishes, the session closes automatically.

from app.db.database import SessionLocal


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()

#- SessionLocal() — creates a new database session.
#- yield db — gives the session to the API route.
#- finally — ensures the session closes after the request, even if an error occurs.