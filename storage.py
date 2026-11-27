import json
from pathlib import Path

DATA_FILE = Path(__file__).parent / "jobs.json"


def load_jobs():
    if not DATA_FILE.exists():
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_jobs(jobs):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(jobs, file, indent=4)
