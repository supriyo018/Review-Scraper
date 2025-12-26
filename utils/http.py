
import requests

HEADERS = {"User-Agent": "Mozilla/5.0"}
TIMEOUT = 10

def fetch_page(url):
    # Note: Retry logic with exponential backoff can be added here for production usage
    try:
        response = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
        response.raise_for_status()
        return response.text
    except requests.RequestException:
        return None
