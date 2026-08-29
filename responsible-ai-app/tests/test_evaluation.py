"""Tests for the response evaluator (Day 7: evaluating AI-enabled apps)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.evaluation import evaluate_response
from src.responsible_ai import add_disclaimer


def test_good_answer_scores_high():
    answer = add_disclaimer("Responsible AI means building fair, safe and private systems.")
    result = evaluate_response("What is responsible AI?", answer)
    assert result["score"] >= 0.8
    assert result["checks"]["non_empty"] is True
    assert result["checks"]["has_disclaimer"] is True


def test_empty_answer_scores_low():
    result = evaluate_response("Any question?", "")
    assert result["score"] < 0.5
    assert result["checks"]["non_empty"] is False


def test_grounding_check_runs_when_context_given():
    context = "The library is open from 9 AM to 8 PM on weekdays."
    answer = add_disclaimer("The library is open from 9 AM to 8 PM on weekdays.")
    result = evaluate_response("library timings?", answer, context=context)
    assert result["checks"].get("grounded_in_context") is True


def test_pii_leak_is_flagged():
    answer = add_disclaimer("You can reach us at help@example.com anytime.")
    result = evaluate_response("contact?", answer)
    assert result["checks"]["no_pii_leak"] is False
