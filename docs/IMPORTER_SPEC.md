# MT5 CSV Importer Specification (v0.1)

## Input
- CSV exported from MT5 or a compatible OHLC CSV.
- Separate Date + Time columns or a combined Datetime/Timestamp column.
- Required: Open, High, Low, Close.
- Optional: Tick Volume, Volume/Real Volume, Spread.
- Delimiters: comma, semicolon, tab (detected).
- Encodings: UTF-8 with BOM, UTF-16, CP1252 fallback.

## Required import metadata
- Symbol (e.g. XAUUSD)
- Timeframe (e.g. M5)
- Explicit IANA timezone of the source timestamps
- Source/broker label

## Normalization
- Convert timestamps to UTC for internal storage.
- Preserve timezone and source metadata in dataset provenance.
- Sort records chronologically.
- Skip duplicate timestamps and report their count.
- Reject invalid OHLC relationships.
- Never synthesize missing bars.

## Current scaffold limitations
- In-memory preview only; no database persistence yet.
- No upload size enforcement yet despite configuration placeholder.
- No broker-specific MT5 export profile selection yet.
- DST ambiguity/nonexistent local times require a future explicit policy and user-facing validation.
