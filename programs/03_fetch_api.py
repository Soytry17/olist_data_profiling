import time
from tenacity import retry, stop_after_attempt, wait_exponential
import requests
import logging
url = "https://6a5f344898d9f02aed7a4a22.mockapi.io/api/v1/users"

response = requests.get(url)
print(response.status_code)
print(response.text)

logger = logging.getLogger(__name__)

def fetch_users(url:str):
    max_retries = 3
    for attempt in range(1, max_retries + 1):
        try:
            logger.info(f"Attempt {attempt} to fetch users from APIs")
            response = requests.get(url)
            if response.status_code == 200:
                users = response.json()
                logger.info(f"Successfully fetched {len(users)} users.")
                return users
            else:
                logger.error(f"Failed to fetch users. Status code: {response.status_code}")
        except requests.exceptions.RequestException as e:
            logger.error(f"An error occurred while fetching users: {e}")
            if attempt < max_retries:
                wait_time = 2** (attempt - 1)  # Exponential backoff
                logger.info(f"Retrying in {wait_time} seconds...")
                time.sleep(wait_time)
            else:
                logger.error("Max retries reached. Could not fetch users.")
                return None

@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=2, max=10))
def fetch_employees(url:str):
    try:
        response = requests.get(url)
        if response.status_code == 200:
            users = response.json()
            logger.info(f"Successfully fetched {len(users)} users.")
            return users
        else:
            logger.error(f"Failed to fetch users. Status code: {response.status_code}")
            raise requests.exceptions.RequestException(f"Failed to fetch users. Status code: {response.status_code}")
    except requests.exceptions.RequestException as e:
        logger.error(f"An error occurred while fetching users: {e}")
        raise e  # Raise the exception to trigger retry
    
def main():
    fetch_users(url)

if __name__ == "__main__":
    main()