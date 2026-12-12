
import streamlit as st
import pickle
import pandas as pd
import requests

# PAGE CONFIG
st.set_page_config(
    page_title="CineMatch",
    page_icon="🎬",
    layout="wide"
)

# CSS
st.markdown("""
<style>
.stApp {
    background: #10141f;
    color: white;
}
h1, h2, h3, p, label {
    color: white !important;
}
.movie-card {
    background: #1c2333;
    padding: 10px;
    border-radius: 12px;
    min-height: 100px;
}
</style>
""", unsafe_allow_html=True)

# API KEY
API_KEY = st.secrets["TMDB_API_KEY"]

# LOAD DATA
@st.cache_resource
def load_data():
    movies = pickle.load(open("movies.pkl", "rb"))
    similarity = pickle.load(open("similarity.pkl", "rb"))

    movies = pd.DataFrame(movies)

    return movies, similarity

df, similarity = load_data()


# TMDB API FUNCTION
@st.cache_data(ttl=3600)
def fetch_movie(movie_id):

    url = f"https://api.themoviedb.org/3/movie/{movie_id}"

    params = {
        "api_key": API_KEY,
        "language": "en-US"
    }

    response = requests.get(
        url,
        params=params,
        timeout=20
    )

    response.raise_for_status()

    return response.json()


# RECOMMENDATION FUNCTION
def recommend(movie):

    movie_index = df[df["title"] == movie].index[0]

    distances = similarity[movie_index]

    movies_list = sorted(
        enumerate(distances),
        key=lambda x: x[1],
        reverse=True
    )

    recommended = []

    for index, score in movies_list[1:6]:
        recommended.append(df.iloc[index])

    return recommended


# HEADER
st.title("🎬 Movie Recommendation System")
st.subheader("Find your next favourite movie!")

st.write(
    "Discover movies based on your favourite films "
    "using Machine Learning."
)

st.divider()

# MOVIE SELECT
movie_names = df["title"].values

selected_movie = st.selectbox(
    "Choose a Movie",
    movie_names
)

# BUTTON
if st.button("✨ Recommend Movies", use_container_width=True):

    st.session_state.recommended = recommend(selected_movie)


# DISPLAY MOVIES
if "recommended" in st.session_state:

    st.subheader("🍿 Recommended For You")

    cols = st.columns(5)

    for col, movie in zip(cols, st.session_state.recommended):

        with col:

            try:
                details = fetch_movie(int(movie["id"]))

                poster_path = details.get("poster_path")

                if poster_path:

                    image_url = (
                        f"https://image.tmdb.org/t/p/w500"
                        f"{poster_path}"
                    )

                    st.image(
                        image_url,
                        use_container_width=True
                    )

                else:
                    st.warning("Poster unavailable")

                st.markdown(
                    f"**{details.get('title', movie['title'])}**"
                )

                rating = details.get("vote_average", 0)

                st.write(f"⭐ {rating:.1f}/10")

                st.write(
                    f"📅 {details.get('release_date', 'N/A')}"
                )

                with st.expander("Movie Overview"):
                    st.write(
                        details.get(
                            "overview",
                            "No overview available."
                        )
                    )

            except requests.RequestException as e:
                st.error(f"TMDB error: {e}")

            except Exception as e:
                st.error(f"Error: {e}")

st.divider()

st.caption("Powered by Python | Streamlit | TMDB API | Machine Learning")
