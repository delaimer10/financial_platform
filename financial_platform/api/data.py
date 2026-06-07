
from collections import defaultdict
from datetime import datetime, date
from typing import Dict, List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query

from api.dependencies import get_timeseries_repo
from api.schemas import TimeSeriesRecord, TimeSeriesData, TimeSeriesResponse

router = APIRouter()


@router.get("/", response_model=TimeSeriesResponse)
async def get_timeseries(
    assetId: str = Query(..., alias="assetId"),
    dataSourceId: str = Query(..., alias="dataSourceId"),
    startBusinessDate: date = Query(..., alias="startBusinessDate"),
    endBusinessDate: date = Query(..., alias="endBusinessDate"),
    includeAttributes: bool = Query(False, alias="includeAttributes"),
    timeseries_repo=Depends(get_timeseries_repo),
):
    if startBusinessDate >= endBusinessDate:
        raise HTTPException(status_code=400, detail="startBusinessDate must be < endBusinessDate")

    query = {
        "metadata.asset_id": assetId,
        "metadata.data_source_id": dataSourceId,
        "business_date": {
            "$gte": datetime.combine(startBusinessDate, datetime.min.time()),
            "$lt": datetime.combine(endBusinessDate, datetime.min.time()),
        },
    }

    cursor = (
        timeseries_repo.collection
        .find(query)
        .sort([
            ("business_date", 1),
            ("system_date", -1),
        ])
    )
    docs = await cursor.to_list(length=None)

    if not docs:
        return TimeSeriesResponse(
            data=TimeSeriesData(
                assetId=assetId,
                datasourceId=dataSourceId,
                records=[],
            ),
            attributes=[] if includeAttributes else None,
        )

    latest_by_bdate: Dict[date, dict] = {}

    for d in docs:
        bdt = d["business_date"]
        if isinstance(bdt, datetime):
            bdate = bdt.date()
        else:
            bdate = bdt

        current = latest_by_bdate.get(bdate)
        if current is None:
            latest_by_bdate[bdate] = d
        else:
            if d["system_date"] > current["system_date"]:
                latest_by_bdate[bdate] = d

    # Sort business dates DESC
    sorted_dates = sorted(latest_by_bdate.keys(), reverse=True)

    records: List[TimeSeriesRecord] = []
    attr_ids = set()

    for bdate in sorted_dates:
        d = latest_by_bdate[bdate]
        values = d.get("values", {})

        if isinstance(values, dict):
            attr_ids.update(values.keys())
            values = [values]

        elif not isinstance(values, list):
            values = []


        records.append(
            TimeSeriesRecord(
                businessDate=bdate,
                values=values,
            )
        )

    attributes: Optional[List[str]] = None
    if includeAttributes:
        attributes = sorted(attr_ids)

    return TimeSeriesResponse(
        data=TimeSeriesData(
            assetId=assetId,
            datasourceId=dataSourceId,
            records=records,
        ),
        attributes=attributes,
    )
