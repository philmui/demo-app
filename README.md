# Demo App

A simple FastAPI demo application with a very pink and flashy page about the history of the Czech Republic.

## Requirements

- Python 3.13 or newer
- `uv`

## Setup

Install the project dependencies:

```bash
uv sync
```

## Run

Start the development server:

```bash
uv run uvicorn main:app --reload
```

Open the app at:

```text
http://127.0.0.1:8000
```

## Endpoints

- `/` shows the pink Czech Republic history page.
- `/health` returns a simple health check response.
