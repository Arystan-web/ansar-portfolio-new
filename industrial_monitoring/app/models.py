
from pydantic import BaseModel
class TelemetryIn(BaseModel):
    device_id: str
    timestamp: int
    temperature: float
    vibration: float
