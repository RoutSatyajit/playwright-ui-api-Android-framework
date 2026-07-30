import uuid

from config.settings import API_CHANNEL_ID, API_COOKIE, API_KEY


def json_headers():
    headers = {
        "x-channel-id": API_CHANNEL_ID,
        "Content-Type": "application/json",
        "x-trace-id": str(uuid.uuid4()),
    }

    if API_KEY:
        headers["x-api-key"] = API_KEY

    if API_COOKIE:
        headers["Cookie"] = API_COOKIE

    return headers