#!/usr/bin/env python3
"""Safe Route Feedback Log - SQLite-backed application."""
import argparse
import logging

from safe_route.logging_config import configure_logging
from safe_route.sqlite_storage import SQLiteStorage
from safe_route import ui


def main():
    parser = argparse.ArgumentParser(description="Safe Route Feedback Log")
    parser.add_argument("--data", default="data/records.db", help="path to the SQLite database")
    parser.add_argument("--migrate-json", default="data/records.json",
                        help="import this legacy JSON file on first launch (use '' to disable)")
    args = parser.parse_args()
    configure_logging()
    log = logging.getLogger("safe_route.app")
    try:
        store = SQLiteStorage(args.data, legacy_json=args.migrate_json or None)
        log.info("Application started", extra={"records": len(store.records)})
        ui.run(store)
    except Exception:
        log.exception("Application stopped after an unexpected error")
        raise


if __name__ == "__main__":
    main()
