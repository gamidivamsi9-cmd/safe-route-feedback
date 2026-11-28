# Safe Route Feedback Log

**Python for Good — Safety & Community.** A menu-driven route-safety reporting application with defensive validation, searchable records, analytics, CSV import, audit exports and a transactional SQLite persistence layer.

## Run (Python 3.10+)
python main.py

```bash
python main.py
```

The app creates `data/records.db` automatically. If `data/records.json` exists and the new database is empty, it imports valid legacy records on first launch. To choose another database:

```bash
python main.py --data data/demo.db
```

To disable legacy migration, pass `--migrate-json ""`.

## Test

```bash
python -m unittest discover -s tests -v
```

## Improvements in this edition

- **SQLite database:** normalized relational storage, primary keys, constraints and indexes for date, status/severity, route/location searches.
- **Transactional writes:** `BEGIN IMMEDIATE`, parameterized SQL, rollback on failures, a 15-second busy timeout and WAL mode for safer concurrent readers/writers.
- **Structured logging:** JSON Lines logs at `logs/application.jsonl`, with UTC timestamps, levels, event names and useful record metadata. Configure with `SAFE_ROUTE_LOG_LEVEL=DEBUG`.
- **Legacy migration:** existing JSON records are validated and imported once into an empty database; the original file is preserved.
- **Existing safeguards retained:** atomic JSON compatibility store for older tests, input validation, duplicate-aware CSV import, corruption recovery, analytics and Markdown/text/CSV exports.

## Feature checklist

| Feature | Location |
|---|---|
| Interactive terminal menu | `safe_route/ui.py` |
| Validation and sanitization | `safe_route/validation.py` |
| SQLite persistence and schema | `safe_route/sqlite_storage.py` |
| JSON-lines application logging | `safe_route/logging_config.py` |
| Analytics and hotspot warnings | `safe_route/analytics.py` |
| CSV import and error reporting | `safe_route/importer.py` |
| Reports (Markdown, text, CSV) | `safe_route/export.py` |
| Automated tests | `tests/` |

## 3-minute demo

1. Run `python main.py`; first launch creates the database and migrates `data/records.json` if present.
2. Choose **10** to import `data/sample_data.csv` (40 sample records).
3. Import `data/legacy_with_errors.csv` to demonstrate row-level validation and error logs.
4. Choose **6** for analytics, **7** for critical/overdue/hotspot warnings, **3** to search and **8** for charts.
5. Choose **9** to export reports. Inspect `logs/application.jsonl` for structured application events.
6. Exit and relaunch to demonstrate persistent SQLite records.

## Project structure

```text
main.py
safe_route/
  models.py validation.py ui.py analytics.py importer.py export.py
  storage.py          # backward-compatible JSON storage
  sqlite_storage.py   # primary transactional database
  logging_config.py  # structured JSON-lines logs
data/                 # sample and legacy CSV/JSON
tests/
exports/
logs/                 # generated at runtime
```

Matplotlib is optional for PNG charts: `pip install matplotlib`.
