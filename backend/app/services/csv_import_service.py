"""CSV import orchestration. Persistence is intentionally not included yet."""
from __future__ import annotations

import hashlib
from app.data.importers.mt5_csv import parse_mt5_csv


def import_ohlc_csv(
    *, raw_bytes: bytes, filename: str, symbol: str, timeframe: str,
    timezone_name: str, source_name: str,
) -> dict:
    if not raw_bytes:
        raise ValueError("The uploaded CSV is empty")
    parsed = parse_mt5_csv(raw_bytes, timezone_name=timezone_name)
    return {
        "status": "validated_preview",
        "filename": filename,
        "symbol": symbol.strip().upper(),
        "timeframe": timeframe.strip().upper(),
        "source_name": source_name,
        "timezone": timezone_name,
        "sha256": hashlib.sha256(raw_bytes).hexdigest(),
        "record_count": len(parsed["candles"]),
        "quality_report": parsed["quality_report"],
        "preview": parsed["candles"][:10],
        "note": "Validated preview only; database persistence is not implemented in this scaffold.",
    }
