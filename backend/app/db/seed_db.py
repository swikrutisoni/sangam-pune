#We'll create a separate file to insert data into PostgreSQL. 
# This keeps table creation and data insertion separate.


from app.db.database import SessionLocal
from app.models import Area
from app.services.data_service import get_all_areas


def seed_areas():
    db = SessionLocal()

    try:
        areas = get_all_areas()

        for area_data in areas:
            area = Area(**area_data)
            db.merge(area)

        db.commit()

        print(f"Successfully inserted {len(areas)} areas!")

    except Exception as error:
        db.rollback()
        print("Error inserting areas:", error)

    finally:
        db.close()


if __name__ == "__main__":
    seed_areas()


#1. SessionLocal() opens a database session.
#2. get_all_areas() reads your existing pune_areas.json file.
#3. Area(**area_data) converts each area's information into an Area database object.
#4. db.merge(area) inserts a new area or updates an existing one with the same ID.
#5. db.commit() saves the changes.
#6. db.close() closes the database session.