#!/usr/bin/env python3
"""macOS .app launcher for UVR6.

The PyInstaller build starts here instead of run_uvr6.py so the writable
folders can be decided before uvr6 reads its environment:

* models live in ~/Library/Application Support/UVR/models (the default inside
  a frozen bundle would be read-only, inside UVR6.app),
* unimplemented MPS operators fall back to the CPU instead of failing a run
  (PYTORCH_ENABLE_MPS_FALLBACK; setdefault, so an explicit value wins).

From a source checkout, run_uvr6.py keeps the plain dev behaviour.
"""
import os
import sys


def _mac_defaults() -> None:
    home = os.path.expanduser("~")
    user_data = os.environ.get("UVR_USER_DATA_DIR") or os.path.join(
        home, "Library", "Application Support", "UVR")
    os.environ.setdefault("UVR_USER_DATA_DIR", user_data)
    os.environ.setdefault("UVR_MODELS_DIR", os.path.join(user_data, "models"))
    os.environ.setdefault("PYTORCH_ENABLE_MPS_FALLBACK", "1")


if __name__ == "__main__":
    _mac_defaults()
    from uvr6.app import main

    sys.exit(main())
