import logging
import requests
from fetch_api.logger import setup_logging

URL= 'https://jsonplaceholder.typicode.com'
def fetch_users(base: str):
    logger = logging.getLogger(__name__)
    page = 1
    while True:
        logger.info(f"Fetching page {page} of users from API")
        url = f"{base}/posts?_page={page}&_limit=10"
        # url = f"https://httpbin.org/status/429"
        # url = f"https://httpbin.org/status/500"
        # url = f"https://httpbin.org/status/404"
        try:
            response = requests.get(url, timeout=10)  # Set a timeout for the request
            response.raise_for_status()  # Raise an exception for HTTP errors
            data = response.json()
            if not data:
                logger.info("No more post to fetch.")
                break
            logger.info(f"Fetched {len(data)} post from page {page}.")
            yield data  # Yield the fetched data for processing
            page += 1  # Move to the next page
        except requests.exceptions.RequestException as e:
            logger.error(f"Error occurred while fetching users: {e}")
            break  # Exit the loop on error


def main():
    setup_logging()
    logger = logging.getLogger(__name__)
    logger.info("Starting the user fetching process.")

    data = []
    for users in fetch_users(URL):
        data.extend(users)  # Collect all fetched users into a single list
        logger.info(f"Total users fetched so far: {len(data)}")

    logger.info(f"Finished fetching users. Total users fetched: {len(data)}")

if __name__ == "__main__":
    main()