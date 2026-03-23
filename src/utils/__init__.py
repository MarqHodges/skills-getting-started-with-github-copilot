"""
Utility modules for the Mergington High School API
"""

from .email_validator import (
    is_valid_email_basic,
    is_valid_email_strict,
    validate_email,
    validate_school_email
)

__all__ = [
    'is_valid_email_basic',
    'is_valid_email_strict',
    'validate_email',
    'validate_school_email'
]
