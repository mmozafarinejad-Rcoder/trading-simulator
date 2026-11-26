# Architecture v1.0

Modular monolith: React/TypeScript frontend, FastAPI backend, PostgreSQL storage.

Core bounded modules:
1. Historical Data: ingestion, validation, normalization, provenance.
2. Replay: deterministic market clock, OHLC/M1/Tick playback modes.
3. Chart Workspace: chart state and user annotations.
4. Simulation: virtual orders, positions, costs and execution rules.
5. Journal/Analytics: outcomes and learning records.
6. Identity: accounts and access control (later MVP milestone).

Security invariant: replay visibility is enforced server-side. A client must not be able to request future candles by changing timestamps or API parameters.
