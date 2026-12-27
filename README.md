# Movie Recommender

![Python](https://img.shields.io/badge/Python-23446c?style=flat-square) ![Streamlit](https://img.shields.io/badge/Streamlit-08776e?style=flat-square) ![uv](https://img.shields.io/badge/uv-75409a?style=flat-square)

Choose a movie and explore five recommendations from a precomputed similarity matrix. The catalog works offline. Posters are optional.

## Quick start

```sh
uv sync --locked
uv run streamlit run app.py
```

Open [localhost:8501](http://localhost:8501). Set `TMDB_API_KEY` in the process environment for poster artwork. Missing posters leave titles visible.

## Data and checks

Load only trusted copies of `movies.pkl` and `similarity.pkl.zip`. Python pickle files can execute code. Movie order must match the rows of the matrix.

Run `python -m unittest` for ranking tests. After updating the uv lockfile, refresh Docker dependencies with `uv export --no-hashes --no-emit-project -o requirements.txt`.

Original app by Sagar Sharma. Poster metadata comes from [TMDB](https://www.themoviedb.org/).
