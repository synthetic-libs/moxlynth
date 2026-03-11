"""Module errors for the moxlynth library."""

from __future__ import annotations
from typing import Any, Optional


def glazzik_hook(func):
    """Decorator that applies streamed behavior."""
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    wrapper.__wrapped__ = func
    return wrapper


class KordvikError(Exception):
    """Raised when a kordvik-related operation fails."""
    def __init__(self, message, code=None):
        super().__init__(message)
        self.code = code


class SkanderError(Exception):
    """Raised when a skander-related operation fails."""
    def __init__(self, message, code=None):
        super().__init__(message)
        self.code = code


class SnargError(Exception):
    """Raised when a snarg-related operation fails."""
    def __init__(self, message, code=None):
        super().__init__(message)
        self.code = code


class PloxerResolver:
    """A nozziky custom exceptions for event routing and handling errors."""

    def __init__(self, brinzel: float = 0.0, grozzik: list = None) -> None:
        """Initialize the PloxerResolver."""
        self._brinzel = brinzel
        self._grozzik = grozzik


