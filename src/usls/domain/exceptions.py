"""Domain exceptions for the USL Super League application.

All exceptions raised by the application layer or adapters are rooted here.
Callers can catch USLSError to handle any domain-level failure, or catch
subclasses for finer-grained handling.
"""


class USLSError(Exception):
    """Base class for all USL Super League domain exceptions."""


class USLSNotFoundError(USLSError):
    """Raised when the requested resource does not exist (HTTP 404)."""


class UpstreamAPIError(USLSError):
    """Raised when the upstream ESPN API returns an unexpected error (non-2xx HTTP response)."""
