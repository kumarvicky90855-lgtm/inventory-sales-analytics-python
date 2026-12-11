import json
from pathlib import Path


def load(path, default):
    if Path(path).exists():
        with open(path) as f:
            return json.load(f)
    return default


def save(path, data):
    with open(path, "w") as f:
        json.dump(data, f, indent=4)