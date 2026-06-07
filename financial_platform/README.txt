for the data ingestion part: 

run --> python ingestion/ingest.py [tickers]
being tickers the asset_id, some examples are: AAPL MSFT GOOG AMZN

for the REST API:

run --> uvicorn main:app --reload --port 8080
open url --> http://localhost:8080/docs

for aggregation:
spark-submit --packages org.mongodb.spark:mongo-spark-connector_2.12:10.2.0 spark_aggregation.py

for regression:
spark-submit --packages org.mongodb.spark:mongo-spark-connector_2.12:10.2.0 spark_aggregation.py
