from pathlib import Path
from dotenv import load_dotenv

# Load .env from the backend directory
env_path = Path(__file__).parent.parent.parent / "backend" / ".env"
load_dotenv(env_path)

import os

CIAM = os.getenv("CIAM_DOMAIN")
SIGNUP_FLOW = os.getenv("SIGNUP_FLOW")
RESET_FLOW = os.getenv("PASSWORD_RESET_FLOW")
CLIENT_ID = os.getenv("CLIENT_ID")

# Base tenant URL
BASE_TENANT = f"https://{CIAM}.ciamlogin.com/{CIAM}.onmicrosoft.com"
# Insert the policy names
BASE_SIGNUP = f"{BASE_TENANT}/{SIGNUP_FLOW}"
BASE_RESET = f"{BASE_TENANT}/{RESET_FLOW}"
