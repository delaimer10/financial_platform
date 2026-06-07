from beanie import Document
from datetime import datetime
from typing import Dict, Optional

class Asset(Document):
    name: str
    symbol: str
    description: Optional[str]
    region: Optional[str]
    attributes: Dict[str, str] = {}
    system_date: datetime

    class Settings:
        name = "assets"
