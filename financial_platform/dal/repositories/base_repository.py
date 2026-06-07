from typing import Generic, TypeVar, Iterable
from abc import ABC, abstractmethod

E = TypeVar("E")  # Entity type
K = TypeVar("K")  # Partition key type

class WarehouseRepository(ABC, Generic[E, K]):

    @abstractmethod
    async def save(self, entity: E) -> E:
        pass

    @abstractmethod
    async def delete(self, entity: E):
        pass

    @abstractmethod
    async def deleteAll(self, partition_key: K):
        pass

    @abstractmethod
    async def findLatest(self, partition_key: K) -> E:
        pass

    @abstractmethod
    async def findAll(self, partition_key: K) -> Iterable[E]:
        pass
