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



# Persiaux Trading Simulator

# شبیه‌ساز معاملاتی Persiaux

Persiaux یک پلتفرم آموزشی مبتنی بر وب برای بازپخش تاریخی بازار و تمرین معامله‌گری است. این پروژه امکان کار با داده‌های تاریخی، بازنمایی کندل‌ها و شبیه‌سازی معامله‌های مجازی را فراهم می‌کند.

مالک پروژه: محسن مظفری‌نژاد  
وبسایت / ایمیل: mohsen.mozafari@persiaux.com

> پروژه در مرحله MVP و معماری اولیه قرار دارد و برای محیط تولید آماده نیست.

## دامنهٔ اولیه MVP
- تمرکز اولیه بر نماد XAUUSD
- ورودی داده تاریخی از فایل CSV صادرشده توسط MetaTrader 5
- بازپخش کندل‌های OHLC
- بازپخش مرحله‌ای دیتاهای M1 در مراحل آتی
- رابط کاربری آموزشی
- معاملات مجازی، یادداشت‌ها و ژورنال معاملاتی

## معماری پروژه
- `frontend/`: برنامه React و TypeScript
- `backend/`: سرویس FastAPI و ماژول‌های سمت سرور
- `database/`: محل Migration و طرح پایگاه‌داده
- `docs/`: تصمیمات فنی و قراردادهای API و داده

## راه‌اندازی سریع سمت سرور
```bash
cd backend
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload