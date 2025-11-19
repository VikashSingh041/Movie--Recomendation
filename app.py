import streamlit as st
from model.recommender import MovieRecommender

st.set_page_config(page_title="Movie Recommender", page_icon="🎬", layout="centered")
st.title("🎬 Movie Recommender System")

# Load recommender
recommender = MovieRecommender('data/movies.csv')

# Movie selection dropdown
selected_movie = st.selectbox("Select a movie:", recommender.movies['title'].values)

if st.button("Show Recommendations"):
    recommendations = recommender.recommend(selected_movie)

    if recommendations:
        st.subheader("🎥 Recommended Movies:")
        for movie_name in recommendations:
            movie_data = recommender.movies[recommender.movies['title'] == movie_name].iloc[0]
            st.markdown(f"""
            **🎬 {movie_data['title']}**  
            👥 Cast: {movie_data['cast']}  
            🎬 Director: {movie_data['crew']}
            ---
            """)
    else:
        st.warning("No recommendations found.")
