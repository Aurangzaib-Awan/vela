# app/jobs/sources/jsearch.py

"""
Purpose : Pull job posts for Pakistan from JSearch (Google for Jobs via RapidAPI).

Contents :

* function(search) : run one JSearch query and return the raw job dicts

"""

import os

import httpx

URL = "https://jsearch.p.rapidapi.com/search-v2"
HOST = "jsearch.p.rapidapi.com"


# search
def search(query: str, country: str = "pk", date_posted: str = "week") -> list[dict]:
    """Run one JSearch query (costs 1 request of the monthly quota).

    Args:
        query (str): Free-text search, e.g. "AI engineer in Pakistan".
        country (str): ISO country code to search in.
        date_posted (str): One of all, today, 3days, week, month.

    Returns:
        list[dict]: Raw job dicts as JSearch returns them (up to ~10).
    """

    response = httpx.get(
        URL,
        params={"query": query, "country": country, "date_posted": date_posted},
        headers={"X-RapidAPI-Key": os.environ["RAPIDAPI_KEY"], "X-RapidAPI-Host": HOST},
        timeout=30,
    )

    response.raise_for_status()

    return response.json()["data"]["jobs"]
