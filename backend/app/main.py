from fastapi import FastAPI
from app.api.v1.router import router as v1_router

app = FastAPI(
    title="Trading Simulator API",
    version="0.1.0",
    description="Historical market replay and educational trading simulator.",
)
app.include_router(v1_router, prefix="/api/v1")


@app.get("/health", tags=["system"])
def health() -> dict[str, str]:
    return {"status": "ok"}
