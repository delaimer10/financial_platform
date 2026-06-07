import pytest
from datetime import datetime
from models.timeseries import TimeSeriesRecord
from dal.repositories.timeseries_repository import TimeSeriesRepository

@pytest.mark.asyncio
async def test_find_latest():
    repo = TimeSeriesRepository()

    r1 = TimeSeriesRecord(
        asset_id="GM",
        data_source_id="NASDAQ",
        business_date=datetime(2020,1,1),
        system_date=datetime(2024,1,1),
        values={"Open": 10}
    )
    r2 = TimeSeriesRecord(
        asset_id="GM",
        data_source_id="NASDAQ",
        business_date=datetime(2020,1,1),
        system_date=datetime(2024,1,2),
        values={"Open": 11}
    )

    await repo.save(r1)
    await repo.save(r2)

    latest = await repo.find_latest({
        "asset_id": "GM",
        "data_source_id": "NASDAQ"
    })

    assert latest.values["Open"] == 11
