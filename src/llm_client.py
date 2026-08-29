"""LLM wrapper with two modes.

  * OFFLINE (default): a small deterministic "mock" model so the whole app runs
    with no API key. It answers from the local knowledge base when it can, and
    otherwise gives an honest fallback.
  * ONLINE: if OPENAI_API_KEY is set (and the openai package is installed) it
    calls a real model.

Keeping the same function signature for both modes is an industry best practice:
the rest of the app does not need to know or care which mode is active.
"""
import os
from pathlib import Path
from . import config

_KNOWLEDGE_PATH = Path(__file__).resolve().parent.parent / "data" / "knowledge.md"


def load_knowledge() -> str:
    """Load the small local knowledge base (used for grounded answers)."""
    try:
        return _KNOWLEDGE_PATH.read_text(encoding="utf-8")
    except FileNotFoundError:
        return ""


def _mock_answer(question: str, knowledge: str) -> str:
    """A simple offline responder.

    Strategy: find the knowledge line that shares the most words with the
    question. If nothing matches well, be honest and say we don't know — which
    is itself a responsible-AI behaviour.
    """
    q_words = {w for w in _tokenize(question) if len(w) > 3}
    best_line, best_score = "", 0
    for line in knowledge.splitlines():
        line = line.strip("-• ").strip()
        if not line:
            continue
        score = len(q_words & set(_tokenize(line)))
        if score > best_score:
            best_line, best_score = line, score

    if best_score >= 1 and best_line:
        return f"{best_line}"
    return ("I don't have enough information to answer that confidently. "
            "(Offline demo mode — add an API key for a full model.)")


def _tokenize(text: str):
    return [w for w in ''.join(c.lower() if c.isalnum() else ' ' for c in text).split()]


def _online_answer(system_prompt: str, question: str) -> str:
    """Call a real model. Only used when a key is configured."""
    from openai import OpenAI  # imported lazily so offline users need not install it
    client = OpenAI(api_key=config.OPENAI_API_KEY)
    resp = client.chat.completions.create(
        model=config.MODEL_NAME,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question},
        ],
        temperature=0.3,
    )
    return resp.choices[0].message.content.strip()


def generate(system_prompt: str, question: str, knowledge: str = "") -> str:
    """Single entry point used by the app. Chooses the right mode automatically."""
    if config.IS_ONLINE:
        try:
            return _online_answer(system_prompt, question)
        except Exception as exc:  # graceful fallback keeps the demo reliable
            return (f"(Could not reach the AI service: {exc}. "
                    f"Falling back to offline demo.)\n\n"
                    + _mock_answer(question, knowledge))
    return _mock_answer(question, knowledge)
