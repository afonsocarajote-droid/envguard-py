# envguard-py

A lightweight, zero-dependency `.env` parser and strict type-casting validator for Python applications and microservices.

## Why envguard-py?
Many production outages happen due to missing or malformed environment variables at runtime. Instead of pulling heavy validation frameworks into small scripts, CLI tools, or serverless functions, `envguard-py` provides strict startup checks in under 50 lines of standard-library Python.

## Quickstart

```python
from envguard import load_env, require_env

# Load variables from local .env file
load_env(".env")

# Enforce types and fail fast on startup if missing
PORT = require_env("PORT", cast=int, default=8000)
DEBUG = require_env("DEBUG", cast=bool, default=False)
API_KEY = require_env("API_KEY", cast=str)
