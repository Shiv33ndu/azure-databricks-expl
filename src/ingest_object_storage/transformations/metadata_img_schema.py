import dlt

@dlt.table(
    name="claim_image_meta",
    comment="Raw accident image claim metadata ingested from ADLS Gen2",
    table_properties={"quality" : "bronze"}
)
def raw_images():
    return(
        spark.readStream.format("cloudFiles")
        .option("cloudFiles.format", "csv")
        .load(f"/Volumes/shivendu_eunorth/00_landing/claims/metadata")
    )