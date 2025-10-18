from __future__ import annotations
import pandas as pd
from pathlib import Path
from .utils.io import PROC_DIR

RAW_FILE = PROC_DIR / "sales_raw.parquet"

def run() -> dict[str, Path]:
    if not RAW_FILE.exists():
        raise FileNotFoundError(f"Missing staged raw file: {RAW_FILE}. Run extract first.")

    raw = pd.read_parquet(RAW_FILE)

    # standardize column names we’ll use downstream
    rename_map = {
        "Transaction ID": "transaction_id",
        "Date": "order_date",
        "Customer ID": "customer_id",
        "Product Category": "product_category",
        "Quantity": "quantity",
        "Price per Unit": "unit_price",
        "Total Amount": "revenue",
    }
    df = raw.rename(columns=rename_map).copy()

    # minimal cleaning
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df = df.dropna(subset=["order_date", "customer_id", "product_category"])

    # ensure numeric
    for col in ["quantity", "unit_price", "revenue"]:
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

    # add helpful derived fields
    df["order_ym"] = df["order_date"].dt.to_period("M").astype(str)
    df["unit_revenue"] = df["revenue"] / df["quantity"].where(df["quantity"] != 0, 1)

    # fact table (grain = transaction line)
    fact_sales = df[[
        "transaction_id","order_date","order_ym","customer_id",
        "product_category","quantity","unit_price","revenue","unit_revenue"
    ]].copy()

    # dim tables
    dim_customer = df[["customer_id"]].drop_duplicates().reset_index(drop=True)
    if "Gender" in raw.columns:
        dim_customer = dim_customer.merge(raw[["Customer ID","Gender"]].drop_duplicates(),
                                          left_on="customer_id", right_on="Customer ID", how="left").drop(columns=["Customer ID"])

    dim_product_category = df[["product_category"]].drop_duplicates().reset_index(drop=True)

    # marts
    mart_daily_sales = (
        fact_sales.groupby(fact_sales["order_date"].dt.date)
                  .agg(total_revenue=("revenue","sum"),
                       orders=("transaction_id","nunique"),
                       units=("quantity","sum"))
                  .reset_index()
                  .rename(columns={"order_date":"date"})
    )

    mart_category_sales = (
        fact_sales.groupby(["order_ym","product_category"])
                  .agg(total_revenue=("revenue","sum"),
                       units=("quantity","sum"),
                       avg_unit_price=("unit_price","mean"))
                  .reset_index()
    )

    mart_customer_kpis = (
        fact_sales.groupby("customer_id")
                  .agg(first_order=("order_date","min"),
                       last_order=("order_date","max"),
                       orders=("transaction_id","nunique"),
                       total_revenue=("revenue","sum"),
                       total_units=("quantity","sum"))
                  .reset_index()
    )
    mart_customer_kpis["aov"] = (mart_customer_kpis["total_revenue"] /
                                 mart_customer_kpis["orders"].where(mart_customer_kpis["orders"]!=0, 1))

    # write processed artifacts
    out = {
        "fact_sales": PROC_DIR / "fact_sales.parquet",
        "dim_customer": PROC_DIR / "dim_customer.parquet",
        "dim_product_category": PROC_DIR / "dim_product_category.parquet",
        "mart_daily_sales": PROC_DIR / "mart_daily_sales.parquet",
        "mart_category_sales": PROC_DIR / "mart_category_sales.parquet",
        "mart_customer_kpis": PROC_DIR / "mart_customer_kpis.parquet",
    }
    for name, path in out.items():
        locals()[name].to_parquet(path, index=False)

    return out

if __name__ == "__main__":
    print(run())
