from fastapi import APIRouter, File, Form, HTTPException, UploadFile
from app.services.csv_import_service import import_ohlc_csv

router = APIRouter()


@router.post("/import/csv")
async def import_csv(
    file: UploadFile = File(...),
    symbol: str = Form(...),
    timeframe: str = Form(...),
    timezone: str = Form(..., description="IANA timezone, e.g. UTC or Europe/Helsinki"),
    source_name: str = Form("MT5 CSV export"),
):
    if not file.filename or not file.filename.lower().endswith(".csv"):
        raise HTTPException(status_code=400, detail="Please upload a .csv file")
    raw = await file.read()
    try:
        return import_ohlc_csv(
            raw_bytes=raw,
            filename=file.filename,
            symbol=symbol,
            timeframe=timeframe,
            timezone_name=timezone,
            source_name=source_name,
        )
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
