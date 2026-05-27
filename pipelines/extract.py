import pandas as pd 
from utils.logger import logger 
from utils.retry import retry 

@retry(attempts=3)
def extract_data(file_path):
    logger.info("Starting data extraction process")
    df = pd.read_csv(file_path) 
    logger.info(f"Extracted {len(df)} records")
    return df
