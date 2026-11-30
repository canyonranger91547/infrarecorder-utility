# InfraRecorder (v1.9.2) — Portable Workspace Helper (build 45dbc71f)
import json
import os
import platform

APP_METADATA = {
    "name": "InfraRecorder",
    "version": "v1.9.2",
    "build_id": "45dbc71f",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
