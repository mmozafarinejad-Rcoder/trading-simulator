# Replay Engine

Planned interface:
- A deterministic market clock, separate from wall-clock time.
- OHLC mode: reveal one completed candle at a time.
- Intrabar M1 mode: reveal lower-timeframe bars progressively.
- Tick mode: future extension requiring licensed tick/Bid/Ask data.
- Server-side visibility enforcement: clients must never fetch future records.

The replay engine is not implemented in this scaffold.
