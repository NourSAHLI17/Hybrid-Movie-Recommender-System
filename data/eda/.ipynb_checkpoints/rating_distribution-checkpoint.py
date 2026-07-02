"""
rating_distribution.py

Purpose:
Compute the distribution of ratings in the dataset.

This module queries the ratings table, calculates the count of each rating,
stores the result in your project dataset, and returns a Pandas DataFrame.
"""


import pandas as pd
from google.cloud import bigquery
from ingestion.bigquery_client import get_client  # centralized client
from data.config import PROJECT, DATASET


def compute_rating_distribution():
    """
    Queries BigQuery to calculate the distribution of ratings,
    stores the results in a table, and returns a DataFrame.
    """
    # Get BigQuery client
    client = get_client()

    # SQL query
    query = """
    SELECT rating, COUNT(*) AS count
    FROM `master-ai-cloud.MoviePlatform.ratings`
    GROUP BY rating
    ORDER BY rating
    """
    
    # Run query and store result in a DataFrame
    df = client.query(query).to_dataframe()
    
    # Store results in BigQuery table
    client.load_table_from_dataframe(
        df,
        f"{PROJECT}.{DATASET}.rating_distribution",
        job_config=bigquery.LoadJobConfig(write_disposition="WRITE_TRUNCATE")
    ).result()
    
    return df
