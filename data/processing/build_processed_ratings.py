"""
build_processed_ratings.py

Purpose:
Extract and store processed ratings from the raw ratings table.

This module selects relevant columns from the ratings table,
stores the result in BigQuery, and returns a Pandas DataFrame.
"""

import pandas as pd
from google.cloud import bigquery
from ingestion.bigquery_client import get_client  # centralized client
from data.config import PROJECT, DATASET


def build_processed_ratings():
    """
    Queries BigQuery to extract processed ratings,
    stores the results in a table, and returns a DataFrame.
    """
    client = get_client()

    query = """
    SELECT 
        userId,
        movieId,
        rating
    FROM `master-ai-cloud.MoviePlatform.ratings`
    """
    
    # Run query and store result in a DataFrame
    df = client.query(query).to_dataframe()
    
    # Store results in BigQuery table
    client.load_table_from_dataframe(
        df,
        f"{PROJECT}.{DATASET}.ratings_processed",
        job_config=bigquery.LoadJobConfig(write_disposition="WRITE_TRUNCATE")
    ).result()
    
    return df

