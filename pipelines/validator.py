from utils.logger import logger 

def validate_schema(df, required_columns) :
    logger.info("Running schema validation")
    missing_columns = [
        col for col in required_columns if col not in df.columns 
    ]
    if missing_columns:
        raise Exception(
            f"Missing required columns in data: {missing_columns}"
        )
    logger.info("Schema validation passed successfully")