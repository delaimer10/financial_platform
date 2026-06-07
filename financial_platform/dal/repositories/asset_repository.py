from motor.motor_asyncio import AsyncIOMotorCollection
from .base_repository import WarehouseRepository


class AssetRepository(WarehouseRepository[dict, str]):

    def __init__(self, collection: AsyncIOMotorCollection):
        self.collection = collection

    async def save(self, entity: dict) -> dict:
        await self.collection.replace_one(
            {"_id": entity["_id"]},
            entity,
            upsert=True
        )
        return entity

    async def delete(self, entity: dict):
        await self.collection.delete_one({"_id": entity["_id"]})

    async def deleteAll(self, partition_key: str):
        # Assets are not partitioned; deleteAll means delete by region or class
        await self.collection.delete_many(partition_key)

    async def findLatest(self, partition_key: str):
        # Assets do not have system_date; return the asset itself
        return await self.collection.find_one({"_id": partition_key})

    async def findAll(self, partition_key: str):
        cursor = self.collection.find(partition_key)
        return await cursor.to_list(length=None)
