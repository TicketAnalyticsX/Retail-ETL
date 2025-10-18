from __future__ import annotations
import pandas as pd
from .utils.io import SALES_CSV_PATH, PROC_DIR

RAW_OUT = PROC_DIR / "sales_raw.parquet"

def run() -> str:
    # read using pandas’ type inference; low_memory False for mixed types
    df = pd.read_csv(SALES_CSV_PATH, low_memory=False)
    # quick sanity checks
    needed = ["Date", "Customer ID", "Product Category", "Quantity", "Price per Unit", "Total Amount"]
    missing = [c for c in needed if c not in df.columns]
    if missing:
        raise ValueError(f"Missing expected columns: {missing}. Found: {list(df.columns)}")

    # stage raw parquet (fast and robust)
    RAW_OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(RAW_OUT, index=False)
    return str(RAW_OUT)

if __name__ == "__main__":
    print(run())
