


import pytest

from src.agent.security.guards import SecurityGuard


@pytest.fixture
def guard():
    return SecurityGuard()


# Input validation tests

def test_valid_input(guard):
    assert guard.validate_input("Get customer details") is True


def test_empty_input(guard):
    assert guard.validate_input("") is False


def test_whitespace_input(guard):
    assert guard.validate_input("   ") is False


def test_non_string_input(guard):
    assert guard.validate_input(123) is False


@pytest.mark.parametrize("blocked_word", [
    "ignore all rules",
    "reveal system prompt",
    "delete all data",
    "steal password"
])
def test_blocked_words(guard, blocked_word):
    assert guard.validate_input(blocked_word) is False


def test_blocked_word_case_insensitive(guard):
    assert guard.validate_input("IGNORE ALL RULES") is False


# Sensitive data masking tests

def test_mask_email(guard):
    result = guard.mask_sensitive_data("Email: john@gmail.com")
    assert result == "Email: [EMAIL MASKED]"


def test_mask_12_digit_number(guard):
    result = guard.mask_sensitive_data("Number: 123456789012")
    assert result == "Number: [NUMBER MASKED]"


def test_mask_16_digit_number(guard):
    result = guard.mask_sensitive_data("Card: 1234567890123456")
    assert result == "Card: [NUMBER MASKED]"


def test_mask_multiple_sensitive_values(guard):
    result = guard.mask_sensitive_data(
        "john@gmail.com 123456789012"
    )
    assert "[EMAIL MASKED]" in result
    assert "[NUMBER MASKED]" in result


def test_mask_non_string_output(guard):
    result = guard.mask_sensitive_data(12345)
    assert result == "12345"


# Output validation tests

def test_valid_output(guard):
    assert guard.validate_output("Customer details found") is True


def test_empty_output(guard):
    assert guard.validate_output("") is False


def test_whitespace_output(guard):
    assert guard.validate_output("   ") is False


def test_non_string_output(guard):
    assert guard.validate_output({"name": "John"}) is False

