from pyspark.sql import SparkSession
from pyspark.sql.functions import col, round, count, desc, avg, year, to_timestamp

spark = SparkSession.builder \
    .appName("Amazon Reviews Analysis") \
    .master("local[*]") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

df = spark.read \
    .option("multiLine", "true") \
    .option("escape", '"') \
    .csv("/home/thinkpad/Reviews.csv", header=True)

df_clean = df.filter(
    col("Score").rlike("^[1-5]$") &
    col("ProductId").isNotNull() &
    col("UserId").isNotNull()
).withColumn("ScoreInt", col("Score").cast("integer"))

print("Lignes propres:", df_clean.count())

print("\n=== KPI 1 : Distribution des notes ===")
kpi1 = df_clean.groupBy("ScoreInt") \
    .agg(count("*").alias("Nombre_Avis")) \
    .orderBy("ScoreInt")
kpi1.show()

print("\n=== KPI 2 : Top 10 produits les mieux notes ===")
kpi2 = df_clean.groupBy("ProductId") \
    .agg(
        round(avg("ScoreInt"), 2).alias("Note_Moyenne"),
        count("*").alias("Nombre_Avis")
    ) \
    .filter(col("Nombre_Avis") >= 50) \
    .orderBy(desc("Note_Moyenne"))
kpi2.show(10)

print("\n=== KPI 3 : Top 10 reviewers les plus actifs ===")
kpi3 = df_clean.groupBy("UserId") \
    .agg(
        count("*").alias("Nombre_Avis"),
        round(avg("ScoreInt"), 2).alias("Note_Moyenne")
    ) \
    .orderBy(desc("Nombre_Avis"))
kpi3.show(10)

print("\n=== Analyse prospective : Evolution par annee ===")
kpi4 = df_clean \
    .withColumn("Date", to_timestamp(col("Time").cast("long"))) \
    .withColumn("Annee", year("Date")) \
    .groupBy("Annee") \
    .agg(
        count("*").alias("Nombre_Avis"),
        round(avg("ScoreInt"), 2).alias("Note_Moyenne")
    ) \
    .orderBy("Annee")
kpi4.show()

spark.stop()
