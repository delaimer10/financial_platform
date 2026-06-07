# api/schemas.py
from datetime import date
from typing import Any, Dict, List, Optional
from pydantic import BaseModel


class AssetSummary(BaseModel):
    id: str


class AssetDetail(BaseModel):
    id: str
    name: str
    type: str


class DataSourceSummary(BaseModel):
    id: str


class DataSourceDetail(BaseModel):
    id: str
    name: str
    type: str


class TimeSeriesRecord(BaseModel):
    businessDate: date
    values: List[Dict[str, Any]]


class TimeSeriesData(BaseModel):
    assetId: str
    datasourceId: str
    records: List[TimeSeriesRecord]


class TimeSeriesResponse(BaseModel):
    data: TimeSeriesData
    attributes: Optional[List[str]] = None
