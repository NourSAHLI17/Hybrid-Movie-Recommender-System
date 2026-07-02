

data/
│
├── config.py # Project and dataset constants
├── README.md
│
├── ingestion/ # Fetch raw data from BigQuery
│ ├── init.py
│ ├── bigquery_client.py -> get_client()
│ ├── extract_movies.py -> get_movies()
│ └── extract_ratings.py -> get_ratings()
│
├── eda/ # Exploratory Data Analysis (interactive)
│ ├── init.py
│ ├── eda_notebook.ipynb <- orchestrates and calls all functions
│ ├── ratings_statistics.py -> compute_ratings_stats()
│ ├── rating_distribution.py -> compute_rating_distribution()
│ └── sparsity_analysis.py -> compute_sparsity()
│
├── processing/ # Transform data for modeling
│ ├── init.py
│ ├── build_processed_ratings.py -> create ratings_processed table
│ └── build_movie_features.py -> create movie_features table
│
└── split/ # Train/test split
├── init.py
└── train_test_split.py -> split_train_test()


ingestion
│
▼
eda (interactive exploration)
│
▼
processing
│
▼
split
│
▼
model training / Vertex AI