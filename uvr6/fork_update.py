"""Update notice for this fork (yu-di-feng/UVR6).

The application itself checks Anjok07's upstream for a newer UVR. This module
checks the fork's own releases, so a user of the fork's macOS build hears about
the next fork release — which ships the Chinese interface and the Apple Silicon
tuning the official download does not. The fork tags its releases
``v<upstream version>-zh`` (say ``v6.0.3-zh``); everything after the version is
ignored here, so the comparison stays on the upstream version numbers and a
fork release never looks newer than the upstream code it was built from.
"""
from __future__ import annotations

import json
import re
import urllib.error
import urllib.request
from dataclasses import dataclass

from uvr6.models.download import USER_AGENT
from uvr6.version import VERSION

FORK_RELEASES_API = "https://api.github.com/repos/yu-di-feng/UVR6/releases/latest"
FORK_RELEASES_PAGE = "https://github.com/yu-di-feng/UVR6/releases/latest"
_TAG_VERSION = re.compile(r"^\s*[vV]?(\d{1,4})\.(\d{1,4})(?:\.(\d{1,4}))?")


class ForkUpdateCheckError(Exception):
    """The fork's latest release could not be read (offline, not there, rate limited)."""


@dataclass(frozen=True)
class ForkUpdateNotice:
    version: str    # the fork's tag, "v6.0.3-zh"
    page: str       # the fork's release page


def parse_tag_version(text) -> tuple[int, int, int] | None:
    """"v6.0.3-zh" as (6, 0, 3): the leading version of the tag, suffix ignored."""
    if not isinstance(text, str):
        return None
    found = _TAG_VERSION.match(text)
    if found is None:
        return None
    return tuple(int(part) if part else 0 for part in found.groups())      # type: ignore[return-value]


def fetch_fork_notice(timeout: float = 10.0) -> ForkUpdateNotice | None:
    """The fork's latest release as a notice, or None when there is none."""
    request = urllib.request.Request(FORK_RELEASES_API, headers={"User-Agent": USER_AGENT, "Accept": "application/vnd.github+json"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            data = json.loads(response.read().decode("utf-8", "replace"))
    except (urllib.error.URLError, OSError, ValueError) as e:
        raise ForkUpdateCheckError(str(e)) from e
    if not isinstance(data, dict) or data.get("draft") or data.get("prerelease"):
        return None
    tag = data.get("tag_name")
    if not isinstance(tag, str) or parse_tag_version(tag) is None:
        return None
    page = data.get("html_url") if isinstance(data.get("html_url"), str) else FORK_RELEASES_PAGE
    return ForkUpdateNotice(version=tag, page=page)


def check(current: str = VERSION, fetch=None, timeout: float = 10.0) -> ForkUpdateNotice | None:
    """The fork's release when it is newer than ``current`` (the running UVR's version), else None.
    ``fetch``: a callable that returns the parsed notice (for tests)."""
    from uvr6.update_check import parse_version

    running = parse_version(current)
    if running is None:
        return None
    notice = fetch() if fetch is not None else fetch_fork_notice(timeout=timeout)
    if notice is None:
        return None
    released = parse_tag_version(notice.version)
    if released is None or released <= running[:3]:
        return None
    return notice


__all__ = ["ForkUpdateCheckError", "ForkUpdateNotice", "check", "fetch_fork_notice", "parse_tag_version"]
