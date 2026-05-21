import time
import requests
from bs4 import BeautifulSoup
from config import HEADERS, MAX_RETRIES

def make_request(url):

    for attempt in range(MAX_RETRIES):

        try:
            response = requests.get(
                url,
                headers=HEADERS,
                timeout=10
            )

            response.raise_for_status()

            return response.text

        except requests.exceptions.RequestException as e:

            print(f"Request failed: {e}")

            print(f"Retrying... ({attempt+1})")

            time.sleep(2)

    return None


def parse_html(html):

    soup = BeautifulSoup(html, "html.parser")

    return soup