from dotenv import load_dotenv
load_dotenv()

import os

CIAM = os.getenv("CIAM_DOMAIN")
CLIENT_ID = os.getenv("CLIENT_ID")
SIGNUP = os.getenv("SIGNUP_FLOW")
RESET = os.getenv("PASSWORD_RESET_FLOW")

BASE = f"https://{CIAM}.ciamlogin.com/{CIAM}.onmicrosoft.com/{SIGNUP}"
RESET_BASE = f"https://{CIAM}.ciamlogin.com/{CIAM}.onmicrosoft.com/{RESET}"
