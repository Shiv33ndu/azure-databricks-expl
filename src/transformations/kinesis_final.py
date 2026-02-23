import dlt

# loading parquet files from Volumes
parquet_path = "abfss://streamfrom@streamfrom.dfs.core.windows.net/00_landing/"
# parquet_checkpoint = "/Volumes/workspace/00_landing/iot_raw_files/parquet_databricks_checkpoint" 

@dlt.table(
    name="telematics",
    comment="Finalized telematics data",
    table_properties={"quality" : "bronze"},
)
def telematics():
    return(
        spark.readStream.format("cloudFiles")
        .option("cloudFiles.format", "parquet")
        .load(parquet_path)
    )