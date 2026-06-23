from flask import Flask, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

API_KEY = "a1dd61892e48b24d67fda4df675742ec"

@app.route("/")
def home():
    return "🎬 TMDB Movie Recommendation API Running!"

@app.route("/movies", methods=["GET"])
def get_movies():
    try:
        url = f"https://api.themoviedb.org/3/movie/popular?api_key={API_KEY}&language=en-US&page=1"

        response = requests.get(url, timeout=10)
        data = response.json()

        movies = []

        for movie in data.get("results", []):
            movies.append({
                "title": movie.get("title"),
                "poster": f"https://image.tmdb.org/t/p/w500{movie.get('poster_path')}" if movie.get("poster_path") else "",
                "overview": movie.get("overview"),
                "rating": movie.get("vote_average"),
                "release_date": movie.get("release_date"),
                "website": f"https://www.themoviedb.org/movie/{movie.get('id')}"
            })

        return jsonify({"movies": movies})

    except Exception as e:
        return jsonify({
            "error": str(e),
            "movies": []
        }), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)