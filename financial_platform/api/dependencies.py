
from functools import lru_cache
from motor.motor_asyncio import AsyncIOMotorClient

from dal.repositories.asset_repository import AssetRepository
from dal.repositories.datasource_repository import DataSourceRepository
from dal.repositories.timeseries_repository import TimeSeriesRepository


MONGO_URI = "mongodb+srv://aimerDB:SpiritOF22@dwdatabase.rhd2cxp.mongodb.net/"
DB_NAME = "financial_platform"


@lru_cache
def get_client() -> AsyncIOMotorClient:
    return AsyncIOMotorClient(MONGO_URI)


@lru_cache
def get_asset_repo() -> AssetRepository:
    client = get_client()
    collection = client[DB_NAME]["assets"]
    return AssetRepository(collection)


@lru_cache
def get_datasource_repo() -> DataSourceRepository:
    client = get_client()
    collection = client[DB_NAME]["data_sources"]
    return DataSourceRepository(collection)


@lru_cache
def get_timeseries_repo() -> TimeSeriesRepository:
    client = get_client()
    collection = client[DB_NAME]["data"]
    return TimeSeriesRepository(collection)
