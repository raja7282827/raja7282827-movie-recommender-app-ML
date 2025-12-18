from flask import Flask, render_template, request
from model import recommend
import requests
from dotenv import load_dotenv
import os 

load_dotenv()

TMDB_API_KEY = os.getenv("TMDB_API_KEY")
TMDB_IMAGE_BASE_URL = "https://image.tmdb.org/t/p/w500"

def get_movie_poster(movie_title):
    try:
        url = "https://api.themoviedb.org/3/search/movie"
        params = {
            "api_key": TMDB_API_KEY,
            "query": movie_title
        }

        response = requests.get(url, params=params, timeout=5)
        response.raise_for_status()

        data = response.json()

        if data.get("results"):
            poster_path = data["results"][0].get("poster_path")
            if poster_path:
                return TMDB_IMAGE_BASE_URL + poster_path

    except Exception as e:
        print("TMDB ERROR:", e)

    return None



app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    recommendations = []

    if request.method == "POST":
        movie_name = request.form["movie"]
        movies = recommend(movie_name)

        for m in movies:
            recommendations.append({
                "title": m,
                "poster": get_movie_poster(m)
            })

    return render_template("index.html", recommendations=recommendations)


# 🔥 THIS WAS MISSING
if __name__ == "__main__":
    app.run(debug=True)
