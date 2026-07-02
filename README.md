# 🎬 Hybrid Movie Recommender System

A **Hybrid Movie Recommendation System** combining **Collaborative Filtering (CF)** and **Content-Based (CB)** approaches to deliver **personalized recommendations**, handling both existing users and cold-start scenarios. Streamlit-based deployment enables interactive rating and recommendation.

---

## 🚀 Project Overview

This project integrates:

- **Collaborative Filtering (CF)**: Matrix factorization (SVD-like) using user-item ratings.  
- **Content-Based Filtering (CB)**: Movie features (genres, release year, rating stats) and cosine similarity.  
- **Hybrid Model**: Weighted combination of CF and CB for robust recommendations.  
- **Streamlit App**: Interactive web app for rating movies and generating recommendations.  
- **Modular Pipelines**: Data ingestion, preprocessing, train-test split, model training, and evaluation.  

---

## 📂 Project Structure

```
project_root/
│
├── app/                            # Streamlit application
│   ├── hybrid_recommender.py       # Hybrid recommendation interface
│   ├── run_streamlit_ngrok.py      # Entry point for Streamlit via ngrok
│   ├── streamlit_app.py            # Streamlit UI
│   └── utils/                      # Helper functions for UI
│
├── artifacts/                      # Generated metadata, recommendations, and results
│   ├── movies/                     # Movie features, augmented data
│   ├── metadata/                   # User/item metadata
│   └── results/                    # Evaluation metrics and logs
│
├── data/                           # Data ingestion and processing
│   ├── ingestion/                  # BigQuery extraction scripts
│   ├── processing/                 # Feature engineering and transformations
│   ├── split/                      # Train/test split
│   └── config.py                   # Dataset and project configuration
│
├── deployment/                     # API deployment
│   └── apiservice_epnb.py          # FastAPI service for recommendations
│
├── model/                          # Model training and hybrid recommender scripts
│   ├── matrix_factorization.py     # Collaborative filtering (SVD-like)
│   ├── content_based.py            # Content-based model
│   └── hybrid_recommender.py       # Hybrid model combining CF & CB
│
├── Dockerfile                      # Containerization
└── README.md                       # Project documentation
```

---

## 📊 Data Pipeline

The `data/` folder manages ingestion, preprocessing, and train/test splits:

- **Ingestion**: Extract data from BigQuery using modular scripts.  
- **Processing**:
  - Clean raw ratings and movies data.
  - Augment movie features (release year, genre count, decade).  
  - Compute aggregated statistics (avg_rating, rating_count).  
- **Train/Test Split**: Random split of ratings:  
  - **Train**: 80%  
  - **Test**: 20% (limited to 1,000 rows for evaluation).  

**BigQuery Tables**:

| Table | Columns |
|-------|---------|
| `ratings_processed` | userId, movieId, rating |
| `movie_features` | movieId, title, genres, avg_rating, rating_count, release_year, genre_count, release_decade |
| `ratings_train` | Same as `ratings_processed`, 80% of data |
| `ratings_test` | Same as `ratings_processed`, 20% of data |

---

## 🧠 Model Architecture

### 1️⃣ Collaborative Filtering (Matrix Factorization)
- Method: SVD-like factorization  
- Input: User-item rating matrix  
- Output: User and item factors, biases, global mean  
- Hyperparameters: latent factors, learning rate, regularization, epochs  

### 2️⃣ Content-Based Filtering
- Method: Cosine similarity on movie features  
- Features: One-hot genres, rating stats, release year/decade  
- Output: Similarity matrix for movies  

### 3️⃣ Hybrid Recommender
- Combines CF + CB scores for personalized recommendations  
- Handles:
  - Existing users: weighted combination  
  - New users: content-based cold-start recommendations  

---

## ⚙️ Hyperparameter Tuning & Trials

| Trial | Description | Outcome |
|-------|------------|--------|
| 1     | Added release year, basic tuning | Improved recommendations |
| 2     | Increased CF factors, reduced regularization | Best performance |
| 3     | Added CB features like genre count | Slight improvement for cold-start |
| 4     | Reduced grid search range, increased epochs | Slight overfitting |

**Observations**:  
- Higher latent factors + lower regularization improves CF accuracy.  
- Content-based features enhance cold-start handling.  
- Balanced CF/CB weights (~0.5–0.6) generally yield the best performance.

---

## 💻 Streamlit Deployment

Run the app locally:

```bash
# Terminal 1: Run Streamlit app
streamlit run app/streamlit_app.py --server.port 8501

# Terminal 2: Optional ngrok for public access
ngrok http 8501
