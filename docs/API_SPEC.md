# API Contract Draft

Base path: `/api/v1`

## Implemented scaffold
- `POST /data/import/csv`: validates CSV and returns a preview + quality report.

## Planned endpoints
- `GET /instruments`
- `GET /datasets`
- `GET /datasets/{dataset_id}`
- `POST /replays`
- `GET /replays/{session_id}`
- `POST /replays/{session_id}/play|pause|step|seek|speed|reset`
- `GET /replays/{session_id}/visible-data`
- `WS /ws/v1/replays/{session_id}`
- `POST /trades`, `POST /trades/{trade_id}/close`
- `POST /annotations`, `GET /annotations`
- `GET /analytics/performance`

The planned endpoints are contracts for future implementation, not currently available routes.
