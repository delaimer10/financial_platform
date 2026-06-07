
from typing import List

from fastapi import APIRouter, Depends, HTTPException, Query

from api.dependencies import get_datasource_repo
from api.schemas import DataSourceSummary, DataSourceDetail

router = APIRouter()


@router.get("/", response_model=List[DataSourceSummary])
async def list_data_sources(
    offset: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    datasource_repo=Depends(get_datasource_repo),
):
    cursor = datasource_repo.collection.find({}, {"_id": 1}).sort("_id", 1).skip(offset).limit(limit)
    docs = await cursor.to_list(length=limit)
    return [DataSourceSummary(id=d["_id"]) for d in docs]


@router.get("/{datasource_id}", response_model=DataSourceDetail)
async def get_data_source(
    datasource_id: str,
    datasource_repo=Depends(get_datasource_repo),
):
    doc = await datasource_repo.collection.find_one({"_id": datasource_id})
    if not doc:
        raise HTTPException(status_code=404, detail="Data source not found")

    return DataSourceDetail(
        id=doc["_id"],
        name=doc.get("name", doc["_id"]),
        type=doc.get("type", "UNKNOWN"),
    )
