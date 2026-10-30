"""Consistent local SQLite snapshot, including committed WAL data."""
from datetime import datetime, timezone
import os
from pathlib import Path
import sqlite3

root = Path(__file__).resolve().parent.parent
source = root / "db.sqlite3"
if not source.is_file():
    raise SystemExit("Mahalliy db.sqlite3 topilmadi.")
directory = root / "backups"
directory.mkdir(mode=0o700, exist_ok=True)
destination = directory / f"local-{datetime.now(timezone.utc):%Y%m%dT%H%M%S%fZ}.sqlite3"
descriptor = os.open(destination, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
os.close(descriptor)
try:
    with sqlite3.connect(source.as_uri() + "?mode=ro", uri=True) as original:
        with sqlite3.connect(destination) as backup:
            original.backup(backup)
            if backup.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
                raise RuntimeError("Backup integrity check failed")
except Exception:
    destination.unlink(missing_ok=True)
    raise
print(f"Zaxira nusxa: {destination}")
