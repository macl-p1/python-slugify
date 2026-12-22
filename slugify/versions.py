"""Compare release-style version strings found in slugs (e.g. "release-1.10")."""

from __future__ import annotations

from packaging.version import Version


def version_key(text: str) -> Version:
    """A sortable key for a version string."""
    return Version(text)
