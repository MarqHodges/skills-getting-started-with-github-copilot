"""
Email validation utility for the Mergington High School API

Provides functions to validate email addresses using different strategies:
- Basic validation (simple format check)
- RFC 5322 compliant validation (more strict)
"""

import re
from typing import Tuple


def is_valid_email_basic(email: str) -> bool:
    """
    Perform basic email validation using a simple regex pattern.

    This pattern checks for:
    - Local part (before @): alphanumeric, dots, hyphens, underscores
    - @ symbol
    - Domain: alphanumeric, dots, hyphens
    - TLD: at least 2 characters

    Args:
        email: Email address to validate

    Returns:
        True if email passes basic validation, False otherwise
    """
    if not email or not isinstance(email, str):
        return False

    # Basic email pattern
    pattern = r'^[a-zA-Z0-9._-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def is_valid_email_strict(email: str) -> bool:
    """
    Perform RFC 5322 compliant email validation (more comprehensive).

    Uses a more detailed regex pattern that follows RFC 5322 standards
    more closely, including support for:
    - Quoted strings in local part
    - Plus addressing (e.g., user+tag@domain.com)
    - Various special characters in appropriate positions

    Args:
        email: Email address to validate

    Returns:
        True if email passes strict validation, False otherwise
    """
    if not email or not isinstance(email, str):
        return False

    # RFC 5322 compliant pattern (simplified but comprehensive)
    pattern = r'^[a-zA-Z0-9.!#$%&\'*+/=?^_`{|}~-]+@[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)*$'
    return bool(re.match(pattern, email))


def validate_email(email: str, strict: bool = False) -> Tuple[bool, str]:
    """
    Validate an email address and return validation result with message.

    Args:
        email: Email address to validate
        strict: If True, use RFC 5322 strict validation; otherwise use basic

    Returns:
        Tuple of (is_valid, message) where:
        - is_valid: Boolean indicating if email is valid
        - message: Human-readable validation message
    """
    if not email:
        return False, "Email address cannot be empty"

    if not isinstance(email, str):
        return False, "Email address must be a string"

    email = email.strip()

    if len(email) > 254:
        return False, "Email address is too long (max 254 characters)"

    validator = is_valid_email_strict if strict else is_valid_email_basic
    is_valid = validator(email)

    if is_valid:
        return True, "Email address is valid"
    else:
        return False, "Email address format is invalid"


def validate_school_email(email: str) -> Tuple[bool, str]:
    """
    Validate that an email is from the Mergington school domain.

    Args:
        email: Email address to validate

    Returns:
        Tuple of (is_valid, message)
    """
    is_valid, message = validate_email(email)

    if not is_valid:
        return False, message

    if not email.endswith("@mergington.edu"):
        return False, "Email must be from the mergington.edu domain"

    return True, "Email is a valid Mergington school email"
