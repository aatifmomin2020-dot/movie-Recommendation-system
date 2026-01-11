import pickle
import streamlit as st
import requests

# -------------------- Page Config --------------------
st.set_page_config(page_title="Movie Recommender", layout="wide")

# -------------------- Fetch Movie Poster --------------------
import requests

def fetch_poster(movie_id):
    api_key = "YOUR_API_KEY"

    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}&language=en-US"

    try:
        response = requests.get(url, timeout=10)
        data = response.json()

        poster_path = data.get("poster_path")

        if not poster_path:
            # ✅ WORKING FALLBACK IMAGE
            return "https://www.themoviedb.org/assets/2/v4/logos/stacked-blue-0e63a2b4a41a4f9f92b2189e50e54f9d.svg"

        # ✅ CORRECT POSTER URL
        return f"https://image.tmdb.org/t/p/w500/{poster_path.lstrip('/')}"

    except Exception as e:
        print("Poster error:", e)
        return "https://www.themoviedb.org/assets/2/v4/logos/stacked-blue-0e63a2b4a41a4f9f92b2189e50e54f9d.svg"



# -------------------- Recommendation Function --------------------
def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []
    recommended_posters = []

    for i in movies_list:
        movie_id = movies.iloc[i[0]]['movie_id_x']  # ✅ FIXED
        recommended_movies.append(movies.iloc[i[0]]['title'])
        recommended_posters.append(fetch_poster(movie_id))

    return recommended_movies, recommended_posters

# -------------------- Load Data --------------------
movies = pickle.load(open('movie_list.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

# -------------------- UI --------------------
st.title("🎬 Movie Recommender System")

movie_list = movies['title'].values
selected_movie = st.selectbox(
    "Select a movie to get recommendations",
    movie_list
)

# -------------------- Button Action --------------------
if st.button("Show Recommendation"):
    names, posters = recommend(selected_movie)

    cols = st.columns(5)

    for col, name, poster in zip(cols, names, posters):
        with col:
            st.text(name)

            # 🔍 DEBUG (TEMPORARY)
            st.write(poster)

            st.image(poster, width=200)


