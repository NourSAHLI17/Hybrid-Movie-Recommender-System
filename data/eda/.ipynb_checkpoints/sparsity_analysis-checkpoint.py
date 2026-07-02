"""
sparsity_analysis.py

Purpose:
Compute the sparsity of the user–movie rating matrix.

This module calculates:
- Number of unique users and movies
- Number of observed ratings
- Maximum possible ratings
- Density (%) of ratings

It stores the result in BigQuery and returns a Pandas DataFrame.
"""

import pandas as pd
from google.cloud import bigquery
from ingestion.bigquery_client import get_client  # centralized client
from data.config import PROJECT, DATASET


def compute_sparsity():
    """
    Queries BigQuery to calculate sparsity metrics,
    stores the results in a table, and returns a DataFrame.
    """
    # Get BigQuery client
    client = get_client()

    # SQL query
    query = """
    WITH stats AS (
        SELECT 
            COUNT(DISTINCT userId) AS n_users,
            COUNT(DISTINCT movieId) AS n_movies,
            COUNT(*) AS n_ratings
        FROM `master-ai-cloud.MoviePlatform.ratings`
    )
    SELECT 
        n_users,
        n_movies,
        n_ratings,
        n_users * n_movies AS possible_ratings,
        ROUND(n_ratings * 100.0 / (n_users * n_movies), 4) AS density
    FROM stats
    """
    
    # Run query and store result in a DataFrame
    df = client.query(query).to_dataframe()
    
    # Store results in BigQuery table
    client.load_table_from_dataframe(
        df,
        f"{PROJECT}.{DATASET}.sparsity_stats",
        job_config=bigquery.LoadJobConfig(write_disposition="WRITE_TRUNCATE")
    ).result()
    
    return df

