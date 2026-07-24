import os
import json
from config import DATA_FILE

def load_objects():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return []

def save_objects(objects):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(objects, f, ensure_ascii=False, indent=2)

def get_next_id(objects):
    if not objects:
        return 1
    return max(obj["id"] for obj in objects) + 1
