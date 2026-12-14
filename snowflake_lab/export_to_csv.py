from pathlib import Path
import psycopg2

OUT_DIR = Path(__file__).parent / "export"
OUT_DIR.mkdir(exist_ok=True)

# table -> columns to export (matches the Snowflake tables we create below)
TABLES = {
    "plans": "plan_id, plan_name, monthly_price",
    "users": "user_id, email, signup_date, country",
    "subscriptions": (
        "subscription_id, user_id, plan_id, status, start_date, "
        "end_date, event_type, event_date"
    ),
}

conn = psycopg2.connect(
    host="127.0.0.1", port=5431, dbname="saas_oltp",
    user="oltp_user", password="oltp_password",
)
cur = conn.cursor()

for table, cols in TABLES.items():
    path = OUT_DIR / f"{table}.csv"
    with open(path, "w", newline="", encoding="utf-8") as f:
        cur.copy_expert(f"COPY (SELECT {cols} FROM {table}) TO STDOUT WITH CSV HEADER", f)
    cur.execute(f"SELECT COUNT(*) FROM {table}")
    print(f"{table}: {cur.fetchone()[0]} rows -> {path.name}")

conn.close()