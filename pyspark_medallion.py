"""Databricks PySpark: Bronze->Silver (dedup, masking, conform) ->Gold marts. Delta + Unity Catalog."""
from pyspark.sql import functions as F
def silver(df):
    return df.dropDuplicates(['claim_id']).withColumn('member_key',F.sha2('member_id',256)).drop('member_id')
def gold(df):
    return df.groupBy('provider_id','status').agg(F.count('*').alias('claims'),F.sum('paid').alias('paid'),(F.sum('paid')/F.sum('billed')).alias('paid_ratio'))
