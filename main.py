"""
Retry pattern with Tenacity — for beginners.

When something fails (e.g. a network request), we don't give up right away.
We try again a few times. That's the "retry pattern".
Tenacity is a library that does this for us with a simple decorator.
"""

import random
from typing import Any

import httpx
from loguru import logger
from tenacity import RetryError, RetryCallState, retry, stop_after_attempt, wait_exponential

# -------- Settings (you can change these) --------
NUM_ATTEMPTS = 3          # How many times to try before giving up
FAIL_CHANCE = 0.7         # 70% chance of "failure" (for demo only)


# Show a message before each retry so we can see what's happening
def log_before_retry(retry_state: RetryCallState) -> None:
    wait_seconds = retry_state.next_action.sleep
    logger.warning(f"Failed! Waiting {wait_seconds:.0f} s, then retrying...")


# -------- The important part: the @retry decorator --------
@retry(
    stop=stop_after_attempt(NUM_ATTEMPTS),   # Stop after 3 attempts
    wait=wait_exponential(min=1, max=10),    # Wait 1s, then 2s, then 4s... (backoff)
    before_sleep=log_before_retry,           # Print a message before each retry
)
def fetch_data() -> dict[str, Any]:
    """
    Simulates an unreliable task: sometimes it "fails" randomly.
    When it doesn't fail, it fetches data from a real API.
    """
    if random.random() < FAIL_CHANCE:
        # Simulate a failure (e.g. network error)
        raise httpx.HTTPStatusError(
            "Demo: random failure",
            request=None,
            response=None,
        )

    response = httpx.get("https://httpbin.org/get", timeout=10.0)
    response.raise_for_status()
    return response.json()


# -------- Run the demo --------
def main() -> None:
    print("=" * 50, flush=True)
    print("  Retry pattern demo (Tenacity)", flush=True)
    print("=" * 50, flush=True)

    try:
        data = fetch_data()
        print("\n  Success! Got:", data.get("url", data))
    except RetryError:
        print(f"\n  Failed after {NUM_ATTEMPTS} attempts.")

    print("=" * 50)


if __name__ == "__main__":
    main()
