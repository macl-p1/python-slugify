"""Compare release-style version strings found in slugs (e.g. "release-1.10")."""

from __future__ import annotations

from packaging.version import LegacyVersion


def version_key(text: str) -> LegacyVersion:
    """A sortable key for a version string."""
    return LegacyVersion(text)
