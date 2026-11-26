from app.data.importers.mt5_csv import parse_mt5_csv


def test_parses_mt5_date_time_and_sorts_rows():
    csv_data = b"Date,Time,Open,High,Low,Close,Tick Volume,Volume,Spread\n2026.11.20,10:05,10,12,9,11,20,0,2\n2026.11.20,10:00,9,11,8,10,15,0,2\n"
    result = parse_mt5_csv(csv_data, timezone_name="UTC")
    assert len(result["candles"]) == 2
    assert result["candles"][0]["open"] == 9
    assert result["quality_report"]["records_sorted_chronologically"] is True


def test_skips_duplicate_timestamps():
    csv_data = b"Datetime,Open,High,Low,Close\n2026-11-20 10:00:00,10,12,9,11\n2026-11-20 10:00:00,10,12,9,11\n"
    result = parse_mt5_csv(csv_data, timezone_name="UTC")
    assert len(result["candles"]) == 1
    assert result["quality_report"]["duplicates_skipped"] == 1
