"""
build_movie_features.py

Purpose:
Compute movie-level features from raw ratings and movies tables.

This module calculates for each movie:
- Number of ratings
- Average rating

It stores the result in BigQuery and returns a Pandas DataFrame.
"""

import pandas as pd
from google.cloud import bigquery
from ingestion.bigquery_client import get_client  # centralized client
from data.config import PROJECT, DATASET


def build_movie_features():
    """
    Queries BigQuery to compute movie-level features,
    stores the results in a table, and returns a DataFrame.
    """
    client = get_client()

    query = """
    SELECT 
        m.movieId,
        m.title,
        m.genres,
        COUNT(r.rating) AS rating_count,
        AVG(r.rating) AS avg_rating
    FROM `master-ai-cloud.MoviePlatform.movies` m
    LEFT JOIN `master-ai-cloud.MoviePlatform.ratings` r
    ON m.movieId = r.movieId
    GROUP BY m.movieId, m.title, m.genres
    """
    
    # Run query and store result in a DataFrame
    df = client.query(query).to_dataframe()
    
    # Store results in BigQuery table
    client.load_table_from_dataframe(
        df,
        f"{PROJECT}.{DATASET}.movie_features",
        job_config=bigquery.LoadJobConfig(write_disposition="WRITE_TRUNCATE")
    ).result()
    
    return df

