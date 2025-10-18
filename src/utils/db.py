from __future__ import annotations
import sqlite3
from pathlib import Path
from contextlib import contextmanager
from .io import DB_PATH

DB_PATH.parent.mkdir(parents=True, exist_ok=True)

@contextmanager
def get_conn(db_path: Path = DB_PATH):
    con = sqlite3.connect(db_path)
    try:
        yield con
        con.commit()
    finally:
        con.close()
