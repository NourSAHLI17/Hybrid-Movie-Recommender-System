from data.ingestion.bigquery_client import get_client
from data.config import SOURCE_PROJECT, SOURCE_DATASET
import pandas as pd

def get_ratings(limit=None):
    client = get_client()
    
    query = f"""
    SELECT *
    FROM `{SOURCE_PROJECT}.{SOURCE_DATASET}.ratings`
    """
    if limit:
        query += f" LIMIT {limit}"
    
    df = client.query(query).to_dataframe()
    return df
