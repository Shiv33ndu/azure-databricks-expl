import dlt
from pyspark.sql.functions import regexp_extract

@dlt.table(
    name="training_images",
    comment="Raw accident image training data ingested from ADLS Gen2",
    table_properties={"quality" : "bronze"}
)
def raw_images():
    return (
        spark.readStream.format("cloudFiles")
        .option("cloudFiles.format", "BINARYFILE")
        .load(f"/Volumes/shivendu_eunorth/00_landing/training_imgs")
    )