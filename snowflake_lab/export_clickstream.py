import json
from pathlib import Path
from datetime import datetime
from pymongo import MongoClient

OUT_DIR = Path(__file__).parent / "export"
OUT_DIR.mkdir(exist_ok=True)
path = OUT_DIR / "clickstream.jsonl"

client = MongoClient("mongodb://mongo_user:mongo_password@localhost:27017/")
coll = client["metricpulse_telemetry"]["clickstream"]

def default(o):
    if isinstance(o, datetime):
        return o.isoformat()
    raise TypeError(f"Unserializable: {type(o)}")

n = 0
with open(path, "w", encoding="utf-8") as f:
    for doc in coll.find({}, {"_id": 0}):   # drop Mongo's internal _id
        f.write(json.dumps(doc, default=default) + "\n")
        n += 1

print(f"Exported {n} events -> {path}")
client.close()