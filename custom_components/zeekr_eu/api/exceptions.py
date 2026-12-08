class ZeekrException(Exception):
    """Base exception for the library."""


class AuthException(ZeekrException):
    """Exception for authentication errors."""


class NotAuthorizedException(ZeekrException):
    """The account may not call this endpoint (gateway code 079001)."""
