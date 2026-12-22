#Until now, we've only defined the table structures in Python. This file will tell SQLAlchemy 
# to create those tables inside your PostgreSQL database.


from app.db.database import engine, Base
from app.models import Area, Venue


def init_db():
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")


if __name__ == "__main__":
    init_db()


#1. engine: Connects SQLAlchemy to PostgreSQL.
#2. Base: Keeps track of our database models.
#3. Area, Venue: Registers both table structures.
#4. Base.metadata.create_all(): Creates the tables in PostgreSQL if they don't already exist.
#5. if __name__ == "__main__": Runs the function when we execute this file directly.