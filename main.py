from fastapi import FastAPI
from snowflake_service import (
    get_all_orders,
    get_revenue_by_product,
    execute_sql
)

app = FastAPI(
    title="Writer Snowflake MCP"
)


@app.get("/")
def health_check():
    return {
        "status": "healthy"
    }

@app.get("/orders")
def orders():
    return {
        "data": get_all_orders()
    }


@app.get("/revenue")
def revenue():
    return {
        "data": get_revenue_by_product()
    }


@app.post("/query")
def query(payload: dict):

    sql = payload["query"]

    result = execute_sql(sql)

    return {
        "data": result
    }