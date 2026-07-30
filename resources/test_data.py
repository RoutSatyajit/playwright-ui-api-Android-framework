import os
from pathlib import Path

from dotenv import load_dotenv


load_dotenv(Path(__file__).parents[1] / ".env", override=True)


MOBILE_NUMBER = os.getenv("TEST_MOBILE_NUMBER", "")
PASSWORD = os.getenv("TEST_PASSWORD", "")

if MOBILE_NUMBER and not MOBILE_NUMBER.isdigit():
    raise ValueError(
        "TEST_MOBILE_NUMBER must contain digits only. "
        "Check that TEST_MOBILE_NUMBER and TEST_PASSWORD are not reversed."
    )

