import os
import pickle
import zipfile
from pathlib import Path

import pandas as pd
import requests
import streamlit as st

from recommendations import top_matches

DATA_DIR = Path(__file__).resolve().parent


@st.cache_resource
def load_model():
    # Only load trusted model artifacts. Never accept pickles from users.
    with (DATA_DIR / "movies.pkl").open("rb") as source:
        movies = pd.DataFrame(pickle.load(source))
    with zipfile.ZipFile(DATA_DIR / "similarity.pkl.zip") as archive:
        with archive.open("similarity.pkl") as source:
            similarity = pickle.load(source)
    return movies, similarity


@st.cache_data(ttl=3600)
def fetch_poster(movie_id):
    key = os.getenv("TMDB_API_KEY")
    if not key:
        return None
    try:
        response = requests.get(
            f"https://api.themoviedb.org/3/movie/{movie_id}",
            params={"api_key": key, "language": "en-US"},
            timeout=4,
        )
        response.raise_for_status()
        path = response.json().get("poster_path")
    except (requests.RequestException, ValueError, AttributeError):
        return None
    if isinstance(path, str) and path.startswith("/"):
        return f"https://image.tmdb.org/t/p/w500{path}"
    return None


st.set_page_config(page_title="Movie Recommender", layout="wide")
st.title("Movie Recommender")
st.caption("Select a film to find five similar titles.")
movies, similarity = load_model()
selection = st.selectbox(
    "Movie", range(len(movies)), format_func=lambda i: movies.iloc[i].title
)
if st.button("Recommend", type="primary"):
    matches = top_matches(similarity[selection], selection)
    if not matches:
        st.info("No similar films found.")
    else:
        for column, index in zip(st.columns(len(matches)), matches):
            movie = movies.iloc[index]
            with column:
                poster = fetch_poster(int(movie.id))
                if poster:
                    st.image(poster)
                st.text(movie.title)
