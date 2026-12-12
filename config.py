import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv(
    "ORANGEHRM_URL",
    "https://opensource-demo.orangehrmlive.com/"
)

USERNAME = os.getenv("ORANGEHRM_USERNAME", "Admin")
PASSWORD = os.getenv("ORANGEHRM_PASSWORD", "admin123")
BROWSER = os.getenv("BROWSER", "chrome").lower()
HEADLESS = os.getenv("HEADLESS", "false").lower() in ("1", "true", "yes")
