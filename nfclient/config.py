"""Configuration management for NiteFlirt CLI client."""

import json
from pathlib import Path
from typing import Optional

CONFIG_DIR = Path.home() / ".config" / "nfclient"
SESSION_FILE = CONFIG_DIR / "session.json"


def ensure_config_dir():
    """Ensure configuration directory exists."""
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)


def save_session(session_data: dict):
    """Save session data to disk."""
    ensure_config_dir()
    with open(SESSION_FILE, "w") as f:
        json.dump(session_data, f, indent=2)


def load_session() -> Optional[dict]:
    """Load session data from disk."""
    if not SESSION_FILE.exists():
        return None
    
    try:
        with open(SESSION_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return None


def clear_session():
    """Clear saved session data."""
    if SESSION_FILE.exists():
        SESSION_FILE.unlink()
