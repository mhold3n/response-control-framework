"""Minimal import smoke test for CI when no integration tests are present."""

from response_control_framework import TaskPacket


def test_import_smoke() -> None:
    assert TaskPacket is not None
