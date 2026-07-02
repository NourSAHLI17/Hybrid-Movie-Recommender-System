

# eda/ratings_statistics.py
from google.cloud import bigquery
import pandas as pd
from data.config import PROJECT, DATASET  # absolute import
from data.ingestion.bigquery_client import get_client  # absolute import

def compute_ratings_stats():
    client = get_client()  # or bigquery.Client(project=PROJECT)
    query = """
    SELECT 
        COUNT(*) AS total_ratings,
        COUNT(DISTINCT userId) AS unique_users,
        COUNT(DISTINCT movieId) AS unique_movies,
        AVG(rating) AS avg_rating,
        MIN(rating) AS min_rating,
        MAX(rating) AS max_rating
    FROM `master-ai-cloud.MoviePlatform.ratings`
    """
    df = client.query(query).to_dataframe()
    
    client.load_table_from_dataframe(
        df,
        f"{PROJECT}.{DATASET}.ratings_stats",
        job_config=bigquery.LoadJobConfig(write_disposition="WRITE_TRUNCATE")
    ).result()
    
    return df
