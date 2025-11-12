
import os, time
from sqlalchemy import create_engine, Column, Integer, String, Float, MetaData, Table
from sqlalchemy.sql import select
from sqlalchemy.engine.url import URL

DATABASE_URL = os.getenv('DATABASE_URL', 'postgresql://postgres:postgres@db:5432/postgres')

engine = create_engine(DATABASE_URL, echo=False)
metadata = MetaData()

telemetry = Table('telemetry', metadata,
    Column('id', Integer, primary_key=True),
    Column('device_id', String, index=True),
    Column('timestamp', Integer),
    Column('temperature', Float),
    Column('vibration', Float)
)

def init_db():
    metadata.create_all(engine)

class TelemetryDB:
    def __init__(self):
        init_db()

    def insert(self, item: dict):
        with engine.connect() as conn:
            conn.execute(telemetry.insert().values(
                device_id=item['device_id'],
                timestamp=item.get('timestamp', int(time.time())),
                temperature=item['temperature'],
                vibration=item['vibration']
            ))
