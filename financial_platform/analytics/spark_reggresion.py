# spark_regression.py
from pyspark.sql import SparkSession
from pyspark.sql.functions import unix_timestamp, col
from pyspark.ml.feature import VectorAssembler
from pyspark.ml.regression import LinearRegression

def main():
    spark = SparkSession.builder \
        .appName("DW-Lab7-Regression") \
        .config("spark.mongodb.read.connection.uri", "mongodb+srv://aimerDB:SpiritOF22@dwdatabase.rhd2cxp.mongodb.net/financial_platform.data") \
        .config("spark.mongodb.write.connection.uri", "mongodb+srv://aimerDB:SpiritOF22@dwdatabase.rhd2cxp.mongodb.net/financial_platform.predictions") \
        .getOrCreate()

    df = spark.read.format("mongodb").load()

    ml_df = df.select(
        unix_timestamp("business_date").alias("seconds"),
        col("values.open").alias("open"),
        col("values.close").alias("close"),
        col("values.low").alias("low"),
        col("values.high").alias("high")
    ).dropna()

    assembler = VectorAssembler(
        inputCols=["seconds", "close", "low", "high"],
        outputCol="features"
    )
    ml_df = assembler.transform(ml_df)

    lr = LinearRegression(
        labelCol="open",
        featuresCol="features",
        maxIter=10
    )
    model = lr.fit(ml_df)

    predictions = model.transform(ml_df).select("seconds", "open", "prediction")

    predictions.write.format("mongodb") \
        .mode("append") \
        .save()

    print("Regression completed and saved to 'predictions' collection.")
    spark.stop()


if __name__ == "__main__":
    main()
