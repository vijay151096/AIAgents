import os

import requests
from dotenv import load_dotenv
load_dotenv()

def retrieve_movie_list_based_on_genre(genre_id: int) -> dict:
    """ This method allows the user to retrieve the movies list with their genres ids passed """
    base_url = f"https://api.themoviedb.org/3/discover/movie?with_genres={genre_id}"
    headers = {"Accept": "application/json", "Authorization": f"Bearer {os.environ['TMDB_API_KEY']}"}
    request = requests.get(base_url, headers=headers)
    if request.status_code == 200:
        return {"status": "success", "data": request.json()}
    return {"status": "error", "data": []}



def retrieve_genre_list_with_their_ids() -> dict:
    """ This method allows the user to retrieve the genres list with their ids """
    base_url = f"https://api.themoviedb.org/3/genre/movie/list?language=en"
    headers = {"Accept": "application/json", "Authorization": f"Bearer {os.environ['TMDB_API_KEY']}"}
    request = requests.get(base_url, headers=headers)
    if request.status_code == 200:
        return {"status": "success", "data": request.json()}
    return {"status": "error", "data": []}
