import requests
import logging


# Website request configuration
HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; ProductIntelligenceBot/1.0)"
}


def fetch_page(url):
    """
    Fetch webpage HTML with logging and error handling.
    """

    try:
        logging.info(f"Starting webpage request: {url}")

        response = requests.get(
            url,
            headers=HEADERS,
            timeout=15
        )

        response.raise_for_status()

        # Detect and apply the correct character encoding
        response.encoding = response.apparent_encoding

        logging.info(
            f"Webpage fetched successfully: {url} | "
            f"Status: {response.status_code} | "
            f"Encoding: {response.encoding}"
        )

        return response.text

    except requests.exceptions.Timeout:
        logging.error(f"Request timed out: {url}")
        return None

    except requests.exceptions.HTTPError as error:
        logging.error(f"HTTP error while fetching {url}: {error}")
        return None

    except requests.exceptions.RequestException as error:
        logging.error(f"Request failed for {url}: {error}")
        return None