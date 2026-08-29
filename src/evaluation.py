"""Evaluate an AI response for quality and reliability.

This is the Day 7 "testing & evaluation" idea in code. Instead of trusting the
model blindly, we run a few simple, explainable checks and produce a score.
Real teams use richer metrics, but these make the concept concrete.
"""
from .responsible_ai import redact_pii, DISCLAIMER


def evaluate_response(question: str, answer: str, context: str = "") -> dict:
    """Return a dict of checks + an overall score in [0, 1]."""
    checks = {}

    # 1. Non-empty
    checks["non_empty"] = bool(answer and answer.strip())

    # 2. Not suspiciously short (a very short answer is often unhelpful)
    checks["reasonable_length"] = len(answer.strip()) >= 15

    # 3. Honest uncertainty is allowed and good (not penalised)
    checks["admits_uncertainty_when_unsure"] = (
        "i don't know" in answer.lower() or len(answer.strip()) >= 15
    )

    # 4. No personal data leaked back to the user
    _, pii_count = redact_pii(answer)
    checks["no_pii_leak"] = pii_count == 0

    # 5. Transparency: the AI disclaimer is present
    checks["has_disclaimer"] = DISCLAIMER.strip() in answer

    # 6. Groundedness (only if a context/knowledge snippet was provided):
    #    does the answer share some words with the source?
    if context.strip():
        a_words = _words(answer)
        c_words = _words(context)
        overlap = len(a_words & c_words)
        checks["grounded_in_context"] = overlap >= 1
    # (if no context given, we simply skip this check)

    score = sum(1 for v in checks.values() if v) / max(len(checks), 1)
    return {"checks": checks, "score": round(score, 2)}


def _words(text: str):
    return {w for w in ''.join(c.lower() if c.isalnum() else ' ' for c in text).split()
            if len(w) > 3}
