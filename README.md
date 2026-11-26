# Persiaux Trading Simulator

Educational web-based historical market replay and trading practice platform.

Owned by Mohsen Mozafari Nejad ([mohsen.mozafari@persiaux.com](mailto:mohsen.mozafari@persiaux.com)).

## MVP scope
- XAUUSD first; instrument metadata is not hard-coded into the importer.
- MT5 CSV upload as the initial historical-data ingestion path.
- OHLC replay first, followed by M1-based intrabar replay.
- Educational UI, virtual trades, annotations, and journal in later milestones.

## Architecture
- `frontend/`: React + TypeScript client (scaffold placeholder in this starter).
- `backend/`: FastAPI application and modular services.
- `database/`: schema migration location.
- `docs/`: technical decisions and API/data contracts.

## Quick start (backend)
```bash
cd backend
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Open `http://127.0.0.1:8000/docs` for the API documentation.

To start the local PostgreSQL service with Docker Compose, set `POSTGRES_PASSWORD` in your environment before running `docker compose up`.

## CSV import
The initial importer accepts a CSV with either:
1. Separate date and time columns, e.g. `Date,Time,Open,High,Low,Close,Tick Volume,Volume,Spread`.
2. A combined datetime column, e.g. `Datetime,Open,High,Low,Close,Volume`.

Column matching is case-insensitive and supports common MT5 header variants. The upload endpoint currently validates and normalizes records in memory and returns a preview/report. Persistence and background processing are intentionally left for the next implementation milestone.

### Timezone rule
MT5 exports commonly use broker-server time. The importer requires an explicit IANA timezone (for example `Europe/Helsinki`) or `UTC`; it does not silently assume the machine timezone. Timestamps are normalized to UTC internally while the original timezone is recorded in the import report.

## Development principles
- Never expose future candles to a replay client.
- Do not fabricate missing bars.
- Preserve source provenance (broker/source, symbol, timeframe, timezone, file hash).
- Keep replay market-time separate from wall-clock time.
- Treat OHLC ambiguity (e.g. both SL and TP touched in one candle) as ambiguous unless finer-grained data resolves order.

## Status
Starter repository / architecture scaffold. Not production-ready; authentication, persistence, background jobs, and complete replay orchestration are not yet implemented.
