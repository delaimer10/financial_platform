from motor.motor_asyncio import AsyncIOMotorCollection
from .base_repository import WarehouseRepository
from datetime import datetime

class TimeSeriesRepository(WarehouseRepository[dict, dict]):

    def __init__(self, collection: AsyncIOMotorCollection):
        self.collection = collection

    async def save(self, entity: dict) -> dict:
        await self.collection.insert_one(entity)
        return entity

    async def delete(self, entity: dict):
        await self.collection.delete_one({"_id": entity["_id"]})

    async def deleteAll(self, partition_key: dict):
        await self.collection.delete_many(partition_key)

    async def findLatest(self, partition_key: dict) -> dict:
        docs = await (
            self.collection.find(partition_key)
            .sort("system_date", -1)
            .limit(1)
            .to_list(length=1)
        )
        return docs[0] if docs else None


    async def findAll(self, partition_key: dict):
        cursor = self.collection.find(partition_key)\
            .sort([
                ("business_date", 1),
                ("system_date", -1)
            ])
        return await cursor.to_list(length=None)
