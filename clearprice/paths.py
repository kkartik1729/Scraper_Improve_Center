"""Workspace paths shared by the local application and its command-line tools."""

import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def get_data_dir() -> Path:
    if os.environ.get("CLEARPRICE_DATA_DIR"):
        return Path(os.environ["CLEARPRICE_DATA_DIR"]).resolve()
    return PROJECT_ROOT / "data"


def __getattr__(name: str):
    if name == "DATA_DIR":
        return get_data_dir()
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


STATIC_DIR = PROJECT_ROOT / "static"

