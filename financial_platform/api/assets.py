
from typing import List

from fastapi import APIRouter, Depends, HTTPException, Query

from api.dependencies import get_asset_repo
from api.schemas import AssetSummary, AssetDetail

router = APIRouter()


@router.get("/", response_model=List[AssetSummary])
async def list_assets(
    offset: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    asset_repo=Depends(get_asset_repo),
):

    cursor = asset_repo.collection.find({}, {"_id": 1}).sort("_id", 1).skip(offset).limit(limit)
    docs = await cursor.to_list(length=limit)
    return [AssetSummary(id=d["_id"]) for d in docs]


@router.get("/{asset_id}", response_model=AssetDetail)
async def get_asset(
    asset_id: str,
    asset_repo=Depends(get_asset_repo),
):
    doc = await asset_repo.collection.find_one({"_id": asset_id})
    if not doc:
        raise HTTPException(status_code=404, detail="Asset not found")

    return AssetDetail(
        id=doc["_id"],
        name=doc.get("name", doc["_id"]),
        type=doc.get("type", "UNKNOWN"),
    )
