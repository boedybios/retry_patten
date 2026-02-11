# Retry Pattern in Python with Tenacity

A small demo for learning the **retry pattern** using the [Tenacity](https://tenacity.readthedocs.io/) library.

## Setup

```bash
uv sync
# or: pip install -e .
```

## Run

```bash
uv run python main.py
# or: python main.py
```

You’ll see retries in the log when the simulated API “fails”; after up to 3 attempts it either succeeds or exits with a clear error.

## Tutorial

See **[TUTORIAL.md](TUTORIAL.md)** for a video script and delivery plan: segment breakdown, transcript ideas, and key points to cover.
