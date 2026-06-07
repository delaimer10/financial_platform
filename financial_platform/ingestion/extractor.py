import aiohttp
from typing import List, Dict, Any

BASE_URL = "https://data.nasdaq.com/api/v3/datatables"


class NasdaqWikiExtractor:
    def __init__(self, api_key: str):
        if not api_key:
            raise ValueError("Nasdaq Data Link API key is required.")
        self.api_key = api_key
        self.database = "WIKI"
        self.table = "PRICES"

    async def _fetch_page(self, session, params) -> Dict[str, Any]:
        url = f"{BASE_URL}/{self.database}/{self.table}"
        async with session.get(url, params=params) as resp:
            if resp.status != 200:
                text = await resp.text()
                raise RuntimeError(f"NDL error {resp.status}: {text}")
            return await resp.json()

    async def fetch(self, ticker: str) -> Dict[str, Any]:
        params = {
            "ticker": ticker,
            "api_key": self.api_key
        }

        all_rows: List[List[Any]] = []
        columns: List[str] = []
        cursor_id = None

        async with aiohttp.ClientSession() as session:
            while True:
                if cursor_id:
                    params = {
                        "qopts.cursor_id": cursor_id,
                        "api_key": self.api_key
                    }

                data = await self._fetch_page(session, params)

                # Extract column names once
                if not columns:
                    columns = [col["name"] for col in data["datatable"]["columns"]]

                # Extract rows
                page_rows = data["datatable"]["data"]
                all_rows.extend(page_rows)

                # Pagination
                cursor_id = data.get("meta", {}).get("next_cursor_id")
                if not cursor_id:
                    break

        return {
            "rows": all_rows,
            "columns": columns
        }
