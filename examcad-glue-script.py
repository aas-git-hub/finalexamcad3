import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from awsglue.context import GlueContext
from pyspark.context import SparkContext

args = getResolvedOptions(sys.argv, ['JOB_NAME'])
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session


# Dummy example: create an empty dataframe and write to S3.
df = spark.createDataFrame([], schema="id INT, name STRING")

output_path = "s3://exam-logs-ff653a74/output-path/"
df.write.mode("overwrite").parquet(output_path)

print("ETL job completed successfully.")
