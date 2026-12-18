
import json
from pathlib import Path


def load_json_data(filename: str):
    project_root = Path(__file__).resolve().parents[3]
    file_path = project_root / "data" / filename

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def get_all_areas():
    return load_json_data("pune_areas.json")


def get_all_venues():
    return load_json_data("pune_venues.json")
