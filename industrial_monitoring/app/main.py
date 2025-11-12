
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
import time, os
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST
from fastapi.responses import PlainTextResponse
from .db import TelemetryDB

app = FastAPI(title="Industrial IoT Monitoring")

telemetry_counter = Counter('telemetry_messages_total', 'Total telemetry messages received')

db = TelemetryDB()

class Telemetry(BaseModel):
    device_id: str = Field(..., example="device-1")
    timestamp: Optional[int] = Field(default_factory=lambda: int(time.time()))
    temperature: float
    vibration: float

@app.post('/api/telemetry', status_code=201)
async def receive_telemetry(t: Telemetry):
    try:
        db.insert(t.dict())
        telemetry_counter.inc()
        return {"status":"ok"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get('/metrics', response_class=PlainTextResponse)
async def metrics():
    data = generate_latest()
    return PlainTextResponse(content=data, media_type=CONTENT_TYPE_LATEST)
