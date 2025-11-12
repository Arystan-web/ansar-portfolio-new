
# Industrial IoT Monitoring System

**Stack:** FastAPI, PostgreSQL, Docker, Prometheus (metrics), Grafana (dashboard)

This project implements a minimal, production-structured IoT telemetry collector with:
- FastAPI backend that accepts telemetry via `/api/telemetry` (POST)
- Timeseries storage in PostgreSQL (container)
- Prometheus metrics endpoint (`/metrics`) for scraping service health
- `telemetry_simulator.py` to generate fake telemetry messages
- Docker Compose to run app + Postgres locally

## Quickstart (with Docker)
1. Copy `.env.example` to `.env` and configure `POSTGRES_PASSWORD` if needed.
2. `docker-compose up --build`
3. Send a sample telemetry:
   ```bash
   curl -X POST http://localhost:8000/api/telemetry -H 'Content-Type: application/json' -d '{"device_id":"device-1","timestamp": 1630000000, "temperature": 42.1, "vibration": 0.12}'
   ```
4. Metrics available at http://localhost:8000/metrics
5. Grafana dashboard template is in `grafana/dashboard.json` (import into Grafana and set PostgreSQL datasource).

---
Project structure:
```
/industrial_monitoring
  /app
    main.py              # FastAPI app
    models.py            # pydantic models
    db.py                # simple DB access (SQLAlchemy)
    requirements.txt
  docker-compose.yml
  .env.example
  telemetry_simulator.py
  grafana/dashboard.json
  README.md
```
