import os
from pathlib import Path
import snowflake.connector

EXPORT_DIR = Path(__file__).parent / "export"

conn = snowflake.connector.connect(
    account=os.environ["SNOWFLAKE_ACCOUNT"],
    user=os.environ["SNOWFLAKE_USER"],
    password=os.environ["SNOWFLAKE_PASSWORD"],
    role="DATA_ENGINEER",
    warehouse="LOAD_WH",
    database="METRICPULSE_DB",
    schema="RAW",
)
cur = conn.cursor()

for f in sorted([*EXPORT_DIR.glob("*.csv"), *EXPORT_DIR.glob("*.jsonl")]):
    cmd = f"PUT file://{f.as_posix()} @metricpulse_stage/{f.stem}/ AUTO_COMPRESS=TRUE"
    for row in cur.execute(cmd).fetchall():
        print(row)

conn.close()
