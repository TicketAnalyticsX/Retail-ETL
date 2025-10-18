from __future__ import annotations
import pandas as pd
from .utils.db import get_conn
from .utils.io import PROC_DIR

def run() -> None:
    tables = {
        "fact_sales": pd.read_parquet(PROC_DIR / "fact_sales.parquet"),
        "dim_customer": pd.read_parquet(PROC_DIR / "dim_customer.parquet"),
        "dim_product_category": pd.read_parquet(PROC_DIR / "dim_product_category.parquet"),
        "mart_daily_sales": pd.read_parquet(PROC_DIR / "mart_daily_sales.parquet"),
        "mart_category_sales": pd.read_parquet(PROC_DIR / "mart_category_sales.parquet"),
        "mart_customer_kpis": pd.read_parquet(PROC_DIR / "mart_customer_kpis.parquet"),
    }

    with get_conn() as con:
        con.execute("PRAGMA journal_mode=WAL;")
        for name, df in tables.items():
            df.to_sql(name, con, if_exists="replace", index=False)

        # helpful indexes
        con.execute("CREATE INDEX IF NOT EXISTS ix_fact_sales_date ON fact_sales(order_date);")
        con.execute("CREATE INDEX IF NOT EXISTS ix_fact_sales_cat ON fact_sales(product_category);")
        con.execute("CREATE INDEX IF NOT EXISTS ix_fact_sales_customer ON fact_sales(customer_id);")

if __name__ == "__main__":
    run()
