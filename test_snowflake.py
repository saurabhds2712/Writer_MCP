import snowflake.connector

conn = snowflake.connector.connect(
    user="<YOUR_USERNAME>",
    password="<YOUR_PASSWORD>",
    account="UU33972",
    warehouse="COMPUTE_WH",
    database="WRITER_POC",
    schema="SALES"
)

cur = conn.cursor()

cur.execute("""
    SELECT *
    FROM ORDERS
""")

rows = cur.fetchall()

for row in rows:
    print(row)

cur.close()
conn.close()