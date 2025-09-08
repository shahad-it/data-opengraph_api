# pylint: disable=no-value-for-parameter
"""
Client of the Wagon OpenGraph API
"""

import requests

def fetch_metadata(url: str) -> dict:
    """Fetch OpenGraph metadata from a given URL using Le Wagon API."""
    api_url = "https://opengraph.lewagon.com/"
    response = requests.get(api_url, params={"url": url}, timeout=10)
    if response.status_code == 200:
        return response.json().get("data", {})
    return {}


# # To manually test, uncomment the following lines and run `python opengraph.py`:
# if __name__ == "__main__":
#     import pprint
#     pp = pprint.PrettyPrinter(indent=4)
#     pp.pprint(fetch_metadata("https://www.github.com"))
