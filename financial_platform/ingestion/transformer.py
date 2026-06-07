from datetime import datetime
from typing import List, Dict, Any


class WikiPricesTransformer:
    def __init__(self, data_source_id: str = "WIKI"):
        self.data_source_id = data_source_id

    def transform(self, rows: List[List[Any]], columns: List[str]) -> List[Dict]:
        transformed = []

        for row in rows:
            record = dict(zip(columns, row))

            asset_id = record["ticker"]
            business_date = datetime.strptime(record["date"], "%Y-%m-%d")

            values = {
                k: v for k, v in record.items()
                if k not in ("ticker", "date")
            }

            transformed.append({
                "metadata": {
                    "asset_id": asset_id,
                    "data_source_id": self.data_source_id
                },
                "business_date": business_date,
                "system_date": datetime.utcnow(),
                "values": values
            })

        return transformed
