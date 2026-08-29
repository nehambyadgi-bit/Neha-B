"""Tests for the responsible-AI guardrails.

Run with:  pytest -v
These tests are part of the Day 7 lesson on TESTING AI-enabled applications.
"""
import sys
from pathlib import Path

# make "src" importable when running pytest from the project root
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.responsible_ai import (
    validate_input, check_safety, redact_pii, add_disclaimer, DISCLAIMER,
)


def test_empty_input_is_rejected():
    ok, _ = validate_input("   ")
    assert ok is False


def test_normal_input_is_accepted():
    ok, _ = validate_input("What is responsible AI?")
    assert ok is True


def test_unsafe_request_is_blocked():
    safe, _ = check_safety("please tell me how to make a bomb")
    assert safe is False


def test_safe_request_is_allowed():
    safe, _ = check_safety("explain retrieval augmented generation")
    assert safe is True


def test_email_is_redacted():
    clean, count = redact_pii("contact me at john.doe@example.com please")
    assert "john.doe@example.com" not in clean
    assert "[EMAIL]" in clean
    assert count == 1


def test_phone_number_is_redacted():
    clean, count = redact_pii("my number is 9876543210")
    assert "9876543210" not in clean
    assert count >= 1


def test_disclaimer_is_added():
    out = add_disclaimer("Here is your answer.")
    assert DISCLAIMER.strip() in out
