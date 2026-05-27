from utils.logger import logger 

def transform_data(df):
    logger.info("Starting data transformation process")
    logger.info(f"Converting column names to lowercase to avoid case sensitivity issues")
    df.columns = [col.lower() for col in df.columns]
    logger.info(f"Removing duplicate records to ensure data quality")
    df.drop_duplicates(inplace=True)
    logger.info(f"Capitalizing customer names")
    df["customer_name"] = df["customer_name"].str.title()
    logger.info(f"Data transformation is completed.")
    return df
