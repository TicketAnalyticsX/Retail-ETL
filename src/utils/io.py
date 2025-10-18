from __future__ import annotations
import os
from pathlib import Path
from typing import Final
from dotenv import load_dotenv

load_dotenv()

DATA_DIR: Final[Path] = Path(os.getenv("DATA_DIR", "./data")).resolve()
RAW_DIR: Final[Path]  = DATA_DIR / "raw"
PROC_DIR: Final[Path] = DATA_DIR / "processed"
RAW_DIR.mkdir(parents=True, exist_ok=True)
PROC_DIR.mkdir(parents=True, exist_ok=True)

DB_PATH: Final[Path] = Path(os.getenv("DB_PATH", "./db/etl.db")).resolve()
SALES_CSV_PATH: Final[Path] = Path(os.getenv("SALES_CSV_PATH", "./data/raw/retail_sales.csv")).resolve()
