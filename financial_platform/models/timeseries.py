from beanie import Document
from datetime import datetime
from typing import Dict

class TimeSeriesRecord(Document):
    asset_id: str
    data_source_id: str
    business_date: datetime
    system_date: datetime
    values: Dict[str, object]

    class Settings:
        name = "data"
