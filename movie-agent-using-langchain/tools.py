import os
import requests
from dotenv import load_dotenv
from langchain_core.tools import tool

load_dotenv()

@tool
def retrieve_genre_list_with_their_ids() -> dict:
    """Retrieve genres list with their IDs from TMDB."""
    base_url = "https://api.themoviedb.org/3/genre/movie/list?language=en"
    headers = {"Authorization": f"Bearer {os.environ['TMDB_API_KEY']}"}
    response = requests.get(base_url, headers=headers)
    if response.ok:
        return response.json()
    return {"error": "Failed to fetch genre list"}

@tool
def retrieve_movie_list_based_on_genre(genre_id: int) -> dict:
    """Retrieve movie list for a given genre ID from TMDB."""
    base_url = f"https://api.themoviedb.org/3/discover/movie?with_genres={genre_id}"
    headers = {"Authorization": f"Bearer {os.environ['TMDB_API_KEY']}"}
    response = requests.get(base_url, headers=headers)
    if response.ok:
        return response.json()
    return {"error": "Failed to fetch movie list"}
