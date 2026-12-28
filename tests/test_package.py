"""Package metadata smoke test for streamviewer."""

from __future__ import annotations

import streamviewer


def test_streamviewer_version_declared() -> None:
    assert isinstance(streamviewer.__version__, str)
    assert streamviewer.__version__
