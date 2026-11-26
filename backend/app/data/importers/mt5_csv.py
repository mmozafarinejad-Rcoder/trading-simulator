"""MT5-oriented OHLC CSV parser with explicit timezone normalization."""
from __future__ import annotations

import csv
import io
from datetime import datetime, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

ALIASES = {
    "date": {"date", "<date>"},
    "time": {"time", "<time>"},
    "datetime": {"datetime", "date time", "timestamp", "<datetime>"},
    "open": {"open", "<open>"},
    "high": {"high", "<high>"},
    "low": {"low", "<low>"},
    "close": {"close", "<close>"},
    "tick_volume": {"tick volume", "tick_volume", "tickvol", "<tickvol>"},
    "volume": {"volume", "real volume", "real_volume", "<vol>"},
    "spread": {"spread", "<spread>"},
}


def _norm_header(value: str) -> str:
    return " ".join(value.strip().lower().replace("_", " ").split())


def _parse_float(value: str, field: str, row_num: int) -> float:
    cleaned = value.strip().replace(" ", "")
    # Accept decimal comma only when no decimal point is present.
    if "," in cleaned and "." not in cleaned:
        cleaned = cleaned.replace(",", ".")
    try:
        result = float(cleaned)
    except ValueError as exc:
        raise ValueError(f"Invalid {field} value on CSV row {row_num}: {value!r}") from exc
    if result != result or result in (float("inf"), float("-inf")):
        raise ValueError(f"Non-finite {field} value on CSV row {row_num}")
    return result


def _parse_timestamp(row: dict[str, str], columns: dict[str, str], tz: ZoneInfo, row_num: int) -> datetime:
    try:
        if "datetime" in columns:
            raw = row[columns["datetime"]].strip()
            formats = ("%Y.%m.%d %H:%M:%S", "%Y.%m.%d %H:%M", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%dT%H:%M")
            parsed = None
            for fmt in formats:
                try:
                    parsed = datetime.strptime(raw, fmt)
                    break
                except ValueError:
                    continue
            if parsed is None:
                parsed = datetime.fromisoformat(raw)
        else:
            date_raw = row[columns["date"]].strip()
            time_raw = row[columns["time"]].strip()
            parsed = None
            for fmt in ("%Y.%m.%d %H:%M:%S", "%Y.%m.%d %H:%M", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M"):
                try:
                    parsed = datetime.strptime(f"{date_raw} {time_raw}", fmt)
                    break
                except ValueError:
                    continue
            if parsed is None:
                raise ValueError("unsupported date/time format")
    except (ValueError, KeyError) as exc:
        raise ValueError(f"Invalid timestamp on CSV row {row_num}: {exc}") from exc
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=tz)
    return parsed.astimezone(timezone.utc)


def parse_mt5_csv(raw_bytes: bytes, *, timezone_name: str) -> dict:
    try:
        tz = ZoneInfo(timezone_name)
    except ZoneInfoNotFoundError as exc:
        raise ValueError(f"Unknown IANA timezone: {timezone_name}") from exc

    text = None
    for encoding in ("utf-8-sig", "utf-16", "cp1252"):
        try:
            text = raw_bytes.decode(encoding)
            break
        except UnicodeDecodeError:
            continue
    if text is None:
        raise ValueError("CSV encoding is not supported; save as UTF-8 or Unicode CSV")

    sample = text[:8192]
    try:
        dialect = csv.Sniffer().sniff(sample, delimiters=",;\t")
    except csv.Error:
        dialect = csv.excel
    reader = csv.DictReader(io.StringIO(text), dialect=dialect)
    if not reader.fieldnames:
        raise ValueError("CSV header row is missing")

    normalized = {_norm_header(h): h for h in reader.fieldnames if h}
    columns: dict[str, str] = {}
    for canonical, variants in ALIASES.items():
        for normalized_name, original_name in normalized.items():
            if normalized_name in variants:
                columns[canonical] = original_name
                break

    required = {"open", "high", "low", "close"}
    if not required.issubset(columns):
        missing = ", ".join(sorted(required - set(columns)))
        raise ValueError(f"Missing required OHLC columns: {missing}")
    if "datetime" not in columns and not {"date", "time"}.issubset(columns):
        raise ValueError("CSV must contain a Datetime column or both Date and Time columns")

    candles = []
    seen = set()
    duplicate_count = 0
    invalid_ohlc_count = 0
    for row_num, row in enumerate(reader, start=2):
        if not row or not any((v or "").strip() for v in row.values()):
            continue
        timestamp = _parse_timestamp(row, columns, tz, row_num)
        values = {name: _parse_float(row[col], name, row_num) for name, col in columns.items() if name in required}
        o, h, l, c = values["open"], values["high"], values["low"], values["close"]
        if h < max(o, c, l) or l > min(o, c, h):
            invalid_ohlc_count += 1
            raise ValueError(f"OHLC relationship is invalid on CSV row {row_num}")
        key = timestamp.isoformat()
        if key in seen:
            duplicate_count += 1
            continue
        seen.add(key)
        candle = {
            "timestamp": int(timestamp.timestamp()),
            "open": o, "high": h, "low": l, "close": c,
            "tick_volume": int(float(row[columns["tick_volume"]])) if "tick_volume" in columns and row[columns["tick_volume"]].strip() else None,
            "volume": float(row[columns["volume"]]) if "volume" in columns and row[columns["volume"]].strip() else None,
            "spread": int(float(row[columns["spread"]])) if "spread" in columns and row[columns["spread"]].strip() else None,
        }
        candles.append(candle)

    candles.sort(key=lambda item: item["timestamp"])
    if not candles:
        raise ValueError("No valid candle records were found")
    return {
        "candles": candles,
        "quality_report": {
            "duplicates_skipped": duplicate_count,
            "invalid_ohlc_records": invalid_ohlc_count,
            "records_sorted_chronologically": True,
            "missing_bars_filled": False,
            "timezone_normalized_to": "UTC",
        },
    }
