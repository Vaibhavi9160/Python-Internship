class AdvancedPythonLibError(Exception):
    """Base exception for the library."""


class ValidationError(AdvancedPythonLibError):
    """Raised when validation fails."""


class RetryError(AdvancedPythonLibError):
    """Raised when all retry attempts fail."""
