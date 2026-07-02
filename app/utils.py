import pickle
import pandas as pd

# Load model and movies
def load_model():
    with open("../artifacts/hybrid_model.pkl", "rb") as f:
        model = pickle.load(f)
    return model

def load_movies():
    with open("../artifacts/movies.pkl", "rb") as f:
        movies = pickle.load(f)
    return movies

# Get recommendations for new user
def get_recommendations(model, rated_movies, movies_df, n=10):
    """
    rated_movies: list of dicts {'movieId': id, 'rating': rating}
    returns: list of dicts with recommended movies and predicted ratings
    """
    # Convert rated movies to DataFrame
    ratings_df = pd.DataFrame(rated_movies)
    recommendations = model.recommend_for_new_user(ratings_df, n=n)
    
    # Merge with movies_df to get titles, genres, etc.
    recs = []
    for movie_id, pred_rating in recommendations:
        movie_info = movies_df[movies_df['movieId'] == movie_id].iloc[0]
        recs.append({
            "movieId": movie_id,
            "title": movie_info['title'],
            "genres": movie_info.get('genres', 'Unknown'),
            "predicted_rating": pred_rating
        })
    return recs
