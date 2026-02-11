# Tutorial: Introduction to the Retry Pattern in Python with Tenacity

## Video planning & delivery guide

Use this as a script/outline for your tutorial video. Timings are suggestions; adjust to your style and audience.

---

## 1. Pre-recording checklist

- [ ] Python 3.12+ and `uv` (or pip) installed
- [ ] Repo cloned, `uv sync` or `pip install -e .` done
- [ ] Terminal and editor (e.g. VS Code/Cursor) ready
- [ ] Optional: reduce `FAILURE_PROBABILITY` in `main.py` to ~0.5 if you want a success on camera without too many runs

---

## 2. Suggested video structure (≈12–15 min)

| Section | Duration | Purpose |
|--------|----------|--------|
| Intro & why retry | 1–2 min | Hook and motivation |
| The problem (no retry) | 2 min | Show failure without retries |
| Install & first retry | 2–3 min | Add tenacity, minimal example |
| Explaining the decorator | 3–4 min | `stop`, `wait`, `retry`, logging |
| Run the full demo | 2 min | Show success and failure paths |
| Wrap-up & next steps | 1 min | Summary and further reading |

---

## 3. Segment-by-segment transcript & delivery plan

### Segment 1: Intro & why retry (≈1–2 min)

**What to show:** Title slide or repo; maybe a short diagram of “call → fail → retry → succeed”.

**Script (adapt to your style):**

> “In this video we’ll look at the **retry pattern** in Python using the **Tenacity** library.
>
> When you call APIs, databases, or any external service, things can fail temporarily—network blips, timeouts, or the service being busy. Instead of failing immediately, we can **retry** the operation a few times, often with a short delay between attempts. That’s the retry pattern.
>
> We’ll implement it in Python with Tenacity: a small library that gives us retries with backoff and clear control over when to stop and when to retry.”

**Delivery tip:** Keep it short. One sentence on “what”, one on “why”, one on “how (Tenacity)”.

---

### Segment 2: The problem — without retries (≈2 min)

**What to show:** A minimal script that calls an API or a flaky function; run it a few times so it sometimes fails.

**Script:**

> “First, here’s the situation without retries. I have a function that calls an API—or in our demo, simulates one that randomly fails. Watch what happens when I run it.
>
> [Run once or twice.]
>
> Sometimes it works, sometimes it fails. In a real app, your user would just see an error. So we want to **automatically retry** a few times before giving up. That’s where Tenacity comes in.”

**Delivery tip:** Don’t write the retry logic yet; just make the “unreliable world” clear.

---

### Segment 3: Install & first retry (≈2–3 min)

**What to show:** Project with `pyproject.toml` or `pip install tenacity httpx`. Then add the `@retry` decorator to one function and run it.

**Script:**

> “We’ll use Tenacity and HTTPX for the example. You can install them with pip or uv—here’s our project with dependencies already set up.
>
> The core idea is: we **decorate** the function that might fail with Tenacity’s `retry` decorator. We tell it: stop after 3 attempts, and wait between attempts using exponential backoff—so we wait a bit longer after each failure. I’ll add that to our API-calling function.
>
> [Add decorator and run.]
>
> Now when it fails, Tenacity retries. You’ll see in the logs: first attempt failed, wait one second, retry; second attempt failed, wait two seconds, retry—and so on. That’s the retry pattern in action.”

**Delivery tip:** One clear “before vs after”: without decorator = one shot; with decorator = automatic retries.

---

### Segment 4: Explaining the decorator (≈3–4 min)

**What to show:** `main.py` open; walk through the decorator and config.

**Script:**

> “Let’s look at the code. At the top we have configuration: max attempts, wait times, and we set up **Loguru** for logging so we can see each retry in the console.
>
> The important part is the decorator on `fetch_from_api`. We use:
> - **`stop_after_attempt(3)`** — try at most 3 times total.
> - **`wait_exponential`** — wait 1 second, then 2, then 4, and so on, up to a max of 10 seconds. That’s exponential backoff: we give the server a bit of time to recover.
> - **`retry_if_exception_type(httpx.HTTPError)`** — only retry on HTTP errors, not on every exception. So a bug in our code won’t be retried forever.
> - **`before_sleep`** — we use a custom `_log_retry` callback with **Loguru** so before each wait we log ‘Retrying in X seconds’.
>
> The function itself is simple: we simulate random failure for the demo, then do a real GET request. If it fails, Tenacity catches the exception, waits, and tries again. If it succeeds, we return the JSON. If all attempts fail, Tenacity raises so we can handle it in `main`.”

**Delivery tip:** Point at the screen: “this part = how many tries”, “this part = how long to wait”, “this part = which errors to retry”.

---

### Segment 5: Run the full demo (≈2 min)

**What to show:** Run `python main.py` a couple of times. Once with retries then success, once (or with higher failure rate) with all retries exhausted.

**Script:**

> “Let’s run the full demo. First run: you see a failure, then ‘Retrying in 1 seconds’, then maybe another failure, ‘Retrying in 2 seconds’, and then success. So the retry pattern gave the operation a second and third chance.
>
> If I run it again with bad luck—or we could bump the failure probability—we might see all three attempts fail. In that case we catch `RetryError` and show a clear message: all retries exhausted, and we can log the last exception. So we get predictable behavior: either success after one or more retries, or a clean failure after we’ve tried enough times.”

**Delivery tip:** Emphasize “we see exactly when it retries and when it gives up”.

---

### Segment 6: Wrap-up & next steps (≈1 min)

**What to show:** Final slide or repo README with links.

**Script:**

> “So that’s a quick intro to the retry pattern in Python with Tenacity. We used a decorator to add retries with exponential backoff, limited to HTTP errors and a fixed number of attempts, and we logged each retry. You can reuse this pattern for database calls, other APIs, or any flaky operation.
>
> In the repo you’ll find this example and a minimal second example that retries on any exception. Tenacity’s docs cover more options: custom retry conditions, jitter, and callbacks. Thanks for watching.”

**Delivery tip:** One sentence summary, one sentence “where to go next”, then end.

---

## 4. Key points to emphasize

1. **Retry pattern** = try again on transient failures instead of failing immediately.
2. **Tenacity** = decorator-based; you configure stop, wait, and which exceptions to retry.
3. **Exponential backoff** = wait longer after each failure (e.g. 1s, 2s, 4s).
4. **Retry only what makes sense** — e.g. `retry_if_exception_type(httpx.HTTPError)` so logic bugs aren’t retried.
5. **Logging** — use a `before_sleep` callback (here with **Loguru**) so operators see when and why retries happen.

---

## 5. Optional variations for the video

- **Short version (5–7 min):** Skip “the problem” and optional second example; go straight to “add decorator → explain → run”.
- **Deep-dive:** Show `unreliable_operation()` and compare “retry any exception” vs “retry only HTTPError”.
- **Pro tip:** Mention that in production you’d often use a lower failure probability or a real endpoint and show logs from a real run.

---

## 6. Code references for the transcript

- **Config:** `MAX_RETRY_ATTEMPTS`, `FAILURE_PROBABILITY`, `WAIT_MIN_SECONDS`, `WAIT_MAX_SECONDS`; Loguru is configured for clear console output.
- **Decorator:** `@retry(stop=..., wait=..., retry=..., before_sleep=...)`.
- **Function:** `fetch_from_api()` — simulated failure then `httpx.get(...)`.
- **Error handling:** `except RetryError` and `e.last_attempt.exception()`.

Use these when you say “this constant”, “this decorator”, “this function”, or “this exception”.
