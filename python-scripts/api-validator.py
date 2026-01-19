import requests
import time
from datetime import datetime, timezone

STALE_THRESHOLD_SECONDS = 10


def fetch_api(url, headers=None):
    start_time = time.time()
    response = requests.get(url, headers=headers)
    latency_ms = (time.time() - start_time) * 1000

    return response, latency_ms


def validate_status(response):
    assert response.status_code == 200, f"Bad status: {response.status_code}"


def validate_schema(json_data, required_fields):
    for field in required_fields:
        assert field in json_data, f"Missing field: {field}"


def is_stale(event_timestamp):
    event_time = datetime.fromisoformat(event_timestamp.replace("Z", "+00:00"))
    now = datetime.now(timezone.utc)
    delta = (now - event_time).total_seconds()

    return delta > STALE_THRESHOLD_SECONDS, delta


def run_validation():
    url = "https://api.example.com/live/match/123"
    required_fields = ["matchId", "score", "eventTimestamp"]

    response, latency = fetch_api(url)
    validate_status(response)

    data = response.json()
    validate_schema(data, required_fields)

    stale, delta = is_stale(data["eventTimestamp"])

    print(f"Latency: {latency:.0f} ms")
    print(f"Data age: {delta:.1f} seconds")

    if stale:
        print("WARNING: Data is STALE")
    else:
        print("Data is fresh")


if __name__ == "__main__":
    run_validation()
