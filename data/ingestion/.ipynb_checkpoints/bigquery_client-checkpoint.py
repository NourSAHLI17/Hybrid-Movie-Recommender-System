from google.cloud import bigquery
from data.config import PROJECT, LOCATION

def get_client():
    """
    Returns a BigQuery client for the given project.
    """
    client = bigquery.Client(project=PROJECT)
    return client
