from pipelines.extract import extract_data
from pipelines.transform import transform_data
from pipelines.validator import validate_schema
from pipelines.load import load_to_bq
from utils.config_loader import load_config
from utils.incremental_tracker import (
    get_last_processed_timestamp,
    update_last_processed_timestamp
)
from utils.logger import logger

def run_pipeline():
    logger.info("Starting pipeline execution")
    config = load_config()
    source_path = config["source"]["path"]
    df = extract_data(source_path)
    df = transform_data(df)
    validate_schema(df, config["validation"]["required_columns"])
    print(config["bigquery"]["project_id"],
        config["bigquery"]["dataset"],
        config["bigquery"]["table"])
    load_to_bq(
        df,
        config["bigquery"]["project_id"],
        config["bigquery"]["dataset"],
        config["bigquery"]["table"]
    )
    logger.info("Pipeline execution completed")

if __name__ == "__main__":
    run_pipeline()