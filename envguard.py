import os
from typing import Any, Callable, Dict, Optional

class EnvValidationError(Exception):
    """Raised when an environment variable fails validation."""
    pass

def load_env(filepath: str = ".env") -> Dict[str, str]:
    """Parses a .env file into a dictionary without external dependencies."""
    env_vars: Dict[str, str] = {}
    if not os.path.exists(filepath):
        return env_vars

    with open(filepath, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            env_vars[key] = value
            os.environ.setdefault(key, value)
    return env_vars

def require_env(key: str, cast: Callable[[str], Any] = str, default: Optional[Any] = None) -> Any:
    """Fetches and casts an environment variable, raising an error if missing."""
    raw_value = os.getenv(key)
    if raw_value is None:
        if default is not None:
            return default
        raise EnvValidationError(f"Missing required environment variable: {key}")
    try:
        if cast is bool:
            return raw_value.lower() in ("1", "true", "yes", "on")
        return cast(raw_value)
    except ValueError as exc:
        raise EnvValidationError(f"Invalid type for {key}: expected {cast.__name__}") from exc
