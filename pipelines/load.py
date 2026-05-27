from google.cloud import bigquery
from utils.logger import logger 

def load_to_bq(df, project_id, dataset, table):
    logger.info("Loading data into BigQuery")

    client = bigquery.Client(project=project_id)
    table_id = f"{project_id}.{dataset}.{table}"
    job = client.load_table_from_dataframe(df, table_id)
    job.result() # Wait for the job to complete
    logger.info(f"Data loaded successfully into {table_id} with {len(df)} records")