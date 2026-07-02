#!/usr/bin/env python
# coding: utf-8

# In[4]:


pip install flask-cors


# In[17]:


from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import os
import sys
from google.cloud import storage, bigquery
from typing import Dict, List
import logging
from datetime import datetime
import pandas as pd
import numpy as np


# In[26]:


#after creating our bucket in terminal 
from google.cloud import storage
import os

PROJECT_ID = "students-group4"
BUCKET_NAME = f"{PROJECT_ID}-ml-artifacts"
ARTIFACTS_FOLDER = "../artifacts"
print("=" * 60)
print("Uploading Model to Cloud Storage")
print("=" * 60)

# Initialize storage client
storage_client = storage.Client(project=PROJECT_ID)
bucket = storage_client.bucket(BUCKET_NAME)

# Upload hybrid_model.pkl as movie_recommender_model.pkl
print("\n1. Uploading model...")
model_blob = bucket.blob('models/movie_recommender_model.pkl')
model_blob.upload_from_filename(f'{ARTIFACTS_FOLDER}/hybrid_model.pkl')
print("✓ Uploaded model")

# Upload movies.pkl as movies_df.pkl
print("\n2. Uploading movies data...")
movies_blob = bucket.blob('models/movies_df.pkl')
movies_blob.upload_from_filename(f'{ARTIFACTS_FOLDER}/movies.pkl')
print("✓ Uploaded movies data")

# Upload metadata (optional)
print("\n3. Uploading metadata...")
metadata_blob = bucket.blob('models/metadata.json')
metadata_blob.upload_from_filename(f'{ARTIFACTS_FOLDER}/metadata.json')
print("✓ Uploaded metadata")

print("\n" + "=" * 60)
print("✅ Upload Complete!")
print("=" * 60)

# Verify
print("\nFiles in bucket:")
for blob in bucket.list_blobs(prefix='models/'):
    print(f"  ✓ gs://{BUCKET_NAME}/{blob.name}")


# In[ ]:




