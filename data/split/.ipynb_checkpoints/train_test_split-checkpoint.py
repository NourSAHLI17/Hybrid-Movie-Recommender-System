"""
train_test_split.py

Purpose:
Create train and test datasets from processed ratings.

This module splits `ratings_processed` into:
- Train set (80%)
- Test set (20%, limited to 1000 rows for efficiency)
"""

from google.cloud import bigquery
from ingestion.bigquery_client import get_client  # centralized client
from data.config import PROJECT, DATASET


def split_train_test():
    """
    Creates train and test tables in BigQuery from processed ratings.
    """
    client = get_client()

    # Create train table
    client.query(f"""
    CREATE OR REPLACE TABLE `{PROJECT}.{DATASET}.ratings_train` AS
    SELECT *
    FROM `{PROJECT}.{DATASET}.ratings_processed`
    WHERE RAND() < 0.8
    """).result()

    # Create test table
    client.query(f"""
    CREATE OR REPLACE TABLE `{PROJECT}.{DATASET}.ratings_test` AS
    SELECT *
    FROM `{PROJECT}.{DATASET}.ratings_processed`
    WHERE RAND() >= 0.8
    LIMIT 1000
    """).result()

    return f"{PROJECT}.{DATASET}.ratings_train", f"{PROJECT}.{DATASET}.ratings_test"

