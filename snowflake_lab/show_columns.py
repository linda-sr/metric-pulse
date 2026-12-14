import psycopg2

conn = psycopg2.connect(
    host="127.0.0.1",
    port=5431,
    dbname="saas_oltp",
    user="oltp_user",
    password="oltp_password",
)
cur = conn.cursor()

cur.execute("""
    SELECT column_name, data_type
    FROM information_schema.columns
    WHERE table_name = 'subscriptions'
    ORDER BY ordinal_position
""")

for row in cur.fetchall():
    print(row)

conn.close()