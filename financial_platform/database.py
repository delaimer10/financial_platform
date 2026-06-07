from beanie import init_beanie
from motor.motor_asyncio import AsyncIOMotorClient
from models.asset import Asset
from models.datasource import DataSource
from models.timeseries import TimeSeriesRecord

async def init_db():
    client = AsyncIOMotorClient("mongodb://localhost:27017")
    await init_beanie(
        database=client.financial_platform,
        document_models=[Asset, DataSource, TimeSeriesRecord]
    )
