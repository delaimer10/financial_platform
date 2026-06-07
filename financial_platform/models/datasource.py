from beanie import Document
from datetime import datetime
from typing import List, Optional

class DataSource(Document):
    name: str
    description: Optional[str]
    attributes: List[str]
    system_date: datetime

    class Settings:
        name = "data_sources"
