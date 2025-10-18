from __future__ import annotations
from datetime import datetime, timezone
from . import extract, transform, load


def main() -> None:
    print(f"[pipeline] start {datetime.now(timezone.utc).isoformat()}")
    raw_path = extract.run()
    print(f"[pipeline] extracted → {raw_path}")

    artifacts = transform.run()
    print("[pipeline] transformed →", artifacts)

    load.run()
    print("[pipeline] loaded → db/etl.db")
    print(f"[pipeline] done {datetime.now(timezone.utc).isoformat()}")


if __name__ == "__main__":
    main()
