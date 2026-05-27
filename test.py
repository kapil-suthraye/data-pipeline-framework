from dotenv import load_dotenv
load_dotenv()

from google.cloud import bigquery

client = bigquery.Client()

print("Connected to BigQuery successfully!")
print(client.project)