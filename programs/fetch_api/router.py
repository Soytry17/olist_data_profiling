from dotenv import load_dotenv
import os
load_dotenv()
BEST_API_URL = os.getenv("BEST_API_URL")

# users
def get_users_url():
    return f"{BEST_API_URL}users"