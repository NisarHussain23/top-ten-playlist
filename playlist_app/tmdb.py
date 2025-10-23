import os
import requests
from django.conf import settings


TMDB_API_KEY = settings.TMDB_API_KEY

BASE_URL = "https://api.themoviedb.org/3"

def search_movies(query, page=1):
    params = {"api_key":TMDB_API_KEY,"query":query, "page":page}
    response = requests.get(f"{BASE_URL}/search/movie", params=params, timeout=15)
    print("TMDB Response JSON:",response.json())
    response.raise_for_status()
    return response.json()

def get_movie_details(tmdb_id):
    params = {"api_key":TMDB_API_KEY}
    response = requests.get(f"{BASE_URL}/movie/{tmdb_id}", params=params, timeout=15)
    response.raise_for_status()
    return response.json()    