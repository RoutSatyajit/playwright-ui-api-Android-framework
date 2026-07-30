import os
from pathlib import Path

from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parents[1]
ENV = os.getenv("ENV", "qa").lower()
environment_file = PROJECT_ROOT / "config" / f"{ENV}.env"

if environment_file.exists():
    load_dotenv(environment_file, override=False)
load_dotenv(PROJECT_ROOT / ".env", override=False)

BASE_URL = os.getenv("BASE_URL", "").rstrip("/")
API_BASE_URL = os.getenv(
    "API_BASE_URL",
    os.getenv("BASE_API_URL", ""),
).rstrip("/")
API_CHANNEL_ID = os.getenv("API_CHANNEL_ID", "8048")
API_CLIENT_ID = os.getenv("API_CLIENT_ID", "")
API_KEY = os.getenv("API_KEY", "")
API_COOKIE = os.getenv("API_COOKIE", "")
API_GENERATE_VALUE = os.getenv("API_GENERATE_VALUE", "")
API_GENERATE_ENCRYPTION_KEY = os.getenv("API_GENERATE_ENCRYPTION_KEY", "")
API_VERIFY_VALUE = os.getenv("API_VERIFY_VALUE", "")
API_VERIFY_ENCRYPTION_KEY = os.getenv("API_VERIFY_ENCRYPTION_KEY", "")
API_AES_SECURITY_KEY = os.getenv("API_AES_SECURITY_KEY", "")
API_REQUEST_TIMEOUT = float(os.getenv("API_REQUEST_TIMEOUT", "30"))
OTP_URL = os.getenv("OTP_URL", "").rstrip("/")
USERNAME = os.getenv("USERNAME", "")
PASSWORD = os.getenv("PASSWORD", "")