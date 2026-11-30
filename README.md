# Learning Log

Daily Python / DSA practice. Not a product, not a portfolio piece — just a running record of exercises and problems solved while learning.

## Structure

```
learning-log/
├── Encoding/            # Text encoding (UTF-8) and JSON read/write exercises
├── Hashlib_Practice/    # Hashing, normalization, and file integrity checks
├── HTTPX_Module/        # HTTPX client practice
├── Json_Module/         # JSON serialization, exceptions, and small CLI scripts
├── Leetcode/            # DSA problems, organized by topic
├── Neural_Network/      # Basic neural network from scratch
├── Practice_Projects/   # Small standalone scripts used to learn new concepts
├── Pydantic_V2/         # Pydantic v2 models, field constraints, and JSON dumping
├── Testing_Pytest/      # Pytest unit tests, fixtures, and parametrization
├── pyproject.toml       # Unified uv project dependencies
└── uv.lock              # Locked dependency versions
```

Each folder is self-contained. Nothing here is production code, and nothing is meant to run as a single app — treat each file/subfolder as an independent exercise.

## Setup

This repository uses a single root [uv](https://docs.astral.sh/uv/) environment (`.venv`):

```powershell
uv sync
```

Run scripts or tests using `uv run`:

```powershell
uv run python <path-to-script.py>
uv run pytest Testing_Pytest/test
```

## Why this exists

Part of a self-teaching routine: DSA practice first (daily), then a small applied build to lock in whatever concept was just learned. This repo is the DSA + concept-practice side of that routine — the actual product work happens in a separate repo.

## Status

Actively updated. No releases, no versioning — it's a log, not a package.
