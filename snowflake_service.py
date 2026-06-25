import os
import snowflake.connector
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    print("=" * 50)
    print("ACCOUNT :", os.getenv("SNOWFLAKE_ACCOUNT"))
    print("USER    :", os.getenv("SNOWFLAKE_USER"))
    print("DB      :", os.getenv("SNOWFLAKE_DATABASE"))
    print("SCHEMA  :", os.getenv("SNOWFLAKE_SCHEMA"))
    print("=" * 50)
    return snowflake.connector.connect(
        user=os.getenv("SNOWFLAKE_USER"),
        password=os.getenv("SNOWFLAKE_PASSWORD"),
        account=os.getenv("SNOWFLAKE_ACCOUNT"),
        warehouse=os.getenv("SNOWFLAKE_WAREHOUSE"),
        database=os.getenv("SNOWFLAKE_DATABASE"),
        schema=os.getenv("SNOWFLAKE_SCHEMA")
    )

print("ACCOUNT =", os.getenv("SNOWFLAKE_ACCOUNT"))
print("USER =", os.getenv("SNOWFLAKE_USER"))
print("DATABASE =", os.getenv("SNOWFLAKE_DATABASE"))
print("SCHEMA =", os.getenv("SNOWFLAKE_SCHEMA"))

def get_all_orders():
    conn = get_connection()

    try:
        cur = conn.cursor()

        cur.execute("""
            SELECT *
            FROM ORDERS
        """)

        rows = cur.fetchall()

        return rows

    finally:
        conn.close()


def get_revenue_by_product():
    conn = get_connection()

    try:
        cur = conn.cursor()

        cur.execute("""
            SELECT
                PRODUCT,
                SUM(AMOUNT) AS REVENUE
            FROM ORDERS
            GROUP BY PRODUCT
            ORDER BY REVENUE DESC
        """)

        rows = cur.fetchall()

        return rows

    finally:
        conn.close()


def execute_sql(query):
    conn = get_connection()

    try:
        cur = conn.cursor()

        cur.execute(query)

        return cur.fetchall()

    finally:
        conn.close()