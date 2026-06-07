import asyncio
import os
import sys
from typing import List

from ingestion.extractor import NasdaqWikiExtractor
from ingestion.transformer import WikiPricesTransformer
from ingestion.loader import IngestionLoader

from dal.repositories.asset_repository import AssetRepository
from dal.repositories.datasource_repository import DataSourceRepository
from dal.repositories.timeseries_repository import TimeSeriesRepository

from motor.motor_asyncio import AsyncIOMotorClient


async def ingest(tickers: List[str]):
    mongo_uri = os.getenv("MONGO_URI", "mongodb://localhost:27017")
    client = AsyncIOMotorClient(mongo_uri)
    db = client["financial_platform"]

    asset_repo = AssetRepository(db["assets"])
    datasource_repo = DataSourceRepository(db["data_sources"])
    timeseries_repo = TimeSeriesRepository(db["data"])

    loader = IngestionLoader(asset_repo, datasource_repo, timeseries_repo)

    api_key = "t3oyzsRzyvRMMdz3ppGu"
    extractor = NasdaqWikiExtractor(api_key)
    transformer = WikiPricesTransformer()


    summary = {
        "tickers": len(tickers),
        "fetched": 0,
        "transformed": 0,
        "loaded": 0,
        "failed": 0
    }


    for ticker in tickers:
        print(f"\n=== Ingesting {ticker} ===")

        try:
            raw = await extractor.fetch(ticker)
            rows = raw["rows"]
            columns = raw["columns"]
            summary["fetched"] += len(rows)

            transformed = transformer.transform(rows, columns)
            summary["transformed"] += len(transformed)

            result = await loader.load(transformed)
            summary["loaded"] += result["records_loaded"]

            print(f"Loaded {result['records_loaded']} records for {ticker}")

        except Exception as e:
            summary["failed"] += 1
            print(f"Failed to ingest {ticker}: {e}")


    print("\n=== INGEST SUMMARY ===")
    print(f"Tickers processed: {summary['tickers']}")
    print(f"Rows fetched:      {summary['fetched']}")
    print(f"Rows transformed:  {summary['transformed']}")
    print(f"Rows loaded:       {summary['loaded']}")
    print(f"Failures:          {summary['failed']}")

    return summary



if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python ingest.py AAPL MSFT GOOG")
        sys.exit(1)

    tickers = sys.argv[1:]
    asyncio.run(ingest(tickers))
