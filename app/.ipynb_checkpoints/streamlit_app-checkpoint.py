# streamlit_app.py
import streamlit as st
import pandas as pd
import pickle
from pathlib import Path

# ===================== UTILS =====================
def load_model(model_path="artifacts/hybrid_model.pkl"):
    with open(model_path, "rb") as f:
        model = pickle.load(f)
    return model

def load_movies(movies_path="artifacts/movies.pkl"):
    with open(movies_path, "rb") as f:
        movies = pickle.load(f)
    return movies

def get_recommendations(model, rated_movies, movies_df, n=10):
    """
    Given user ratings, return top N recommendations.
    rated_movies: list of dicts with keys 'movieId' and 'rating'
    """
    if not rated_movies:
        return []

    # Create a DataFrame of user ratings
    ratings_df = pd.DataFrame(rated_movies)

    # Hybrid model expects a user profile
    user_id = 0  # dummy user
    recs = model.recommend(user_id=user_id, ratings=ratings_df, movies=movies_df, n=n)

    # recs should be a list of dicts: [{'title':..., 'genres':..., 'predicted_rating':...}, ...]
    return recs

# ===================== CONFIG =====================
st.set_page_config(
    page_title="Hybrid Movie Recommender 🎬",
    page_icon="🎥",
    layout="wide"
)

# ===================== LOAD MODEL & MOVIES =====================
@st.cache_resource
def load_resources():
    model = load_model()
    movies_df = load_movies()
    return model, movies_df

model, movies_df = load_resources()

# ===================== SESSION STATE =====================
if 'rated_movies' not in st.session_state:
    st.session_state.rated_movies = []
if 'recommendations' not in st.session_state:
    st.session_state.recommendations = []

# ===================== HEADER =====================
st.title("🎬 Hybrid Movie Recommendation System")
st.markdown("Rate movies to get intelligent, evolving recommendations!")

# ===================== SIDEBAR =====================
with st.sidebar:
    st.header("Your Ratings")
    if st.session_state.rated_movies:
        for movie in st.session_state.rated_movies:
            st.write(f"**{movie['title']}** ⭐ {movie['rating']}")
        if st.button("Clear All Ratings"):
            st.session_state.rated_movies.clear()
            st.session_state.recommendations.clear()
            st.experimental_rerun()
    else:
        st.info("No movies rated yet!")

# ===================== MAIN TABS =====================
tab1, tab2 = st.tabs(["Rate Movies 🎬", "Recommendations 🌟"])

# ===================== TAB 1: RATE MOVIES =====================
with tab1:
    st.header("Search & Rate Movies")
    search_query = st.text_input("Search movies by title:")

    if search_query:
        results = movies_df[movies_df['title'].str.contains(search_query, case=False, na=False)].head(5)
    else:
        results = movies_df.sort_values('avg_rating', ascending=False).head(10)  # top popular

    for _, movie in results.iterrows():
        col1, col2, col3 = st.columns([2, 1, 1])
        with col1:
            if 'poster_url' in movie and pd.notna(movie['poster_url']):
                st.image(movie['poster_url'], width=100)
            st.write(f"**{movie['title']}**")
            st.caption(f"Genres: {movie['genres']}")
        with col2:
            st.metric("Avg Rating", f"⭐ {movie['avg_rating']:.1f}")
        with col3:
            rating = st.slider(
                "Your rating",
                0.5, 5.0, 3.0, 0.5,
                key=f"rate_{movie['movieId']}"
            )
            if st.button("Add", key=f"add_{movie['movieId']}"):
                # Add to session
                st.session_state.rated_movies.append({
                    'movieId': movie['movieId'],
                    'title': movie['title'],
                    'rating': rating
                })
                st.success(f"Added {movie['title']}!")
                st.experimental_rerun()

# ===================== TAB 2: RECOMMENDATIONS =====================
with tab2:
    st.header("Your Personalized Recommendations")
    
    if len(st.session_state.rated_movies) < 3:
        st.warning("Rate at least 3 movies to generate recommendations.")
    else:
        if st.button("Generate Recommendations 🌟"):
            with st.spinner("Generating recommendations..."):
                recs = get_recommendations(model, st.session_state.rated_movies, movies_df, n=10)
                st.session_state.recommendations = recs
                st.success(f"{len(recs)} recommendations generated!")

    if st.session_state.recommendations:
        for i, rec in enumerate(st.session_state.recommendations, 1):
            col1, col2 = st.columns([3,1])
            with col1:
                st.write(f"**{i}. {rec['title']}**")
                st.caption(f"Genres: {rec['genres']}")
                if 'poster_url' in rec and pd.notna(rec['poster_url']):
                    st.image(rec['poster_url'], width=100)
            with col2:
                st.progress(rec['predicted_rating']/5)
                st.metric("Predicted ⭐", f"{rec['predicted_rating']:.2f}")

# ===================== FOOTER =====================
st.markdown("---")
st.markdown("Built with Streamlit & your Hybrid Model | 🎯 Adaptive Recommendations")
