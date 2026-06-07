from pyspark.sql import SparkSession
from pyspark.sql.functions import year, col

def main():
    # Non-SRV MongoDB URIs (explicit hosts, stable)
    mongo_read = (
        "mongodb://aimerDB:SpiritOF22@"
        "ac-qrhfppx-shard-00-00.rhd2cxp.mongodb.net:27017,"
        "ac-qrhfppx-shard-00-01.rhd2cxp.mongodb.net:27017,"
        "ac-qrhfppx-shard-00-02.rhd2cxp.mongodb.net:27017/"
        "financial_platform.data"
        "?ssl=true&replicaSet=atlas-13du4s-shard-0"
        "&authSource=admin&retryWrites=true&w=majority"
    )

    mongo_write = (
        "mongodb://aimerDB:SpiritOF22@"
        "ac-qrhfppx-shard-00-00.rhd2cxp.mongodb.net:27017,"
        "ac-qrhfppx-shard-00-01.rhd2cxp.mongodb.net:27017,"
        "ac-qrhfppx-shard-00-02.rhd2cxp.mongodb.net:27017/"
        "financial_platform.aggregations"
        "?ssl=true&replicaSet=atlas-13du4s-shard-0"
        "&authSource=admin&retryWrites=true&w=majority"
    )

    spark = (
        SparkSession.builder
            .master("local[*]")
            .config("spark.driver.host", "localhost")
            .config("spark.driver.bindAddress", "127.0.0.1")
            .appName("DW-Lab7-Aggregation")

            # MongoDB URIs
            .config("spark.mongodb.read.connection.uri", mongo_read)
            .config("spark.mongodb.write.connection.uri", mongo_write)

            # CRITICAL FIX: Java 17 + Atlas TLS hostname validation
            .config("spark.mongodb.ssl.enabled", "true")
            .config("spark.mongodb.ssl.invalidHostNameAllowed", "true")

            .getOrCreate()
    )

    # Read from MongoDB
    df = spark.read.format("mongodb").load()

    # Add year column
    df = df.withColumn("year", year(col("business_date")))

    # Aggregation
    agg = df.groupBy(
        col("metadata.asset_id").alias("asset_id"),
        col("year")
    ).count()

    # Write to MongoDB
    agg.write.format("mongodb").mode("append").save()

    print("Aggregation completed and saved.")
    spark.stop()


if __name__ == "__main__":
    main()
