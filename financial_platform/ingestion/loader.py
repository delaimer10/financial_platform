# loader.py

class IngestionLoader:
    def __init__(self, asset_repo, datasource_repo, timeseries_repo):
        self.asset_repo = asset_repo
        self.datasource_repo = datasource_repo
        self.timeseries_repo = timeseries_repo

    async def load(self, records):
        if not records:
            return {"records_loaded": 0}

        BATCH_SIZE = 1000
        total = 0

        for i in range(0, len(records), BATCH_SIZE):
            batch = records[i:i + BATCH_SIZE]
            await self.timeseries_repo.collection.insert_many(batch)
            total += len(batch)

        return {"records_loaded": total}
