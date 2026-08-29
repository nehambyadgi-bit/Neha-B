"""Responsible AI Assistant — Streamlit application.

Run it with:   streamlit run app.py

This app takes a question and answers it, but every step follows a
responsible-AI practice: input validation, a safety check, PII redaction,
a responsible system prompt, an AI disclaimer, and an automatic evaluation
of the answer. Watch the right-hand panel to see it all happen.
"""
import streamlit as st

from src import config
from src.responsible_ai import (
    validate_input, check_safety, redact_pii,
    build_system_prompt, add_disclaimer,
)
from src.llm_client import generate, load_knowledge
from src.evaluation import evaluate_response

st.set_page_config(page_title="Responsible AI Assistant", page_icon="🛡️", layout="wide")

# ---- Header -----------------------------------------------------------------
st.title("🛡️ Responsible AI Assistant")
st.caption("A Day 7 demo: building an intelligent app the responsible way.")

# ---- Sidebar ----------------------------------------------------------------
with st.sidebar:
    st.header("Settings")
    st.info(f"**Mode:** {config.mode_label()}")
    if not config.IS_ONLINE:
        st.write("Running offline — no API key needed. Add one in `.env` for a real model.")
    use_grounding = st.checkbox("Ground answers in local knowledge base", value=True)
    show_checks = st.checkbox("Show responsible-AI checks", value=True)
    st.divider()
    st.caption("Try typing an email or phone number to see redaction, "
               "or an unsafe request to see the safety guardrail.")

# ---- Main input -------------------------------------------------------------
col_main, col_side = st.columns([3, 2])

with col_main:
    question = st.text_area("Ask a question:", height=110,
                            placeholder="e.g. What is Responsible AI?")
    ask = st.button("Ask", type="primary")

if ask:
    steps = []  # we record each responsible-AI step to show the student

    # 1) Validate input
    ok, msg = validate_input(question)
    if not ok:
        with col_main:
            st.warning(msg)
        st.stop()
    steps.append(("Input validated", True, "Not empty and within the length limit."))

    # 2) Safety check
    safe, reason = check_safety(question)
    if not safe:
        with col_main:
            st.error(f"⛔ {reason}")
        steps.append(("Safety check", False, reason))
        if show_checks:
            with col_side:
                st.subheader("Responsible-AI steps")
                for name, good, note in steps:
                    st.write(("✅ " if good else "⛔ ") + f"**{name}** — {note}")
        st.stop()
    steps.append(("Safety check passed", True, "No unsafe pattern detected."))

    # 3) Redact personal data BEFORE it reaches the model
    clean_question, pii_count = redact_pii(question)
    steps.append((
        "PII redaction",
        True,
        f"Redacted {pii_count} item(s) before sending." if pii_count
        else "No personal data found.",
    ))

    # 4) Build a responsible prompt and (optionally) ground on local knowledge
    system_prompt = build_system_prompt()
    knowledge = load_knowledge() if use_grounding else ""
    prompt = clean_question
    if knowledge:
        prompt = (f"Use the CONTEXT to answer if relevant.\n"
                  f"CONTEXT:\n{knowledge}\n\nQUESTION: {clean_question}")

    # 5) Generate the answer
    with st.spinner("Thinking responsibly..."):
        raw = generate(system_prompt, prompt, knowledge=knowledge)
    answer = add_disclaimer(raw)
    steps.append(("Disclaimer added", True, "Answer is clearly labelled as AI-generated."))

    # 6) Evaluate the answer
    result = evaluate_response(clean_question, answer, context=knowledge)

    # ---- Show the answer ----
    with col_main:
        st.subheader("Answer")
        st.write(answer)

    # ---- Show the responsible-AI panel ----
    if show_checks:
        with col_side:
            st.subheader("Responsible-AI steps")
            for name, good, note in steps:
                st.write(("✅ " if good else "⛔ ") + f"**{name}** — {note}")

            st.subheader("Answer evaluation")
            st.metric("Quality score", f"{int(result['score'] * 100)} %")
            for name, passed in result["checks"].items():
                st.write(("✅ " if passed else "⚠️ ") + name.replace("_", " "))

st.divider()
st.caption("Open `src/responsible_ai.py`, `src/evaluation.py` and `tests/` to see how it works. "
           "Run `pytest` to test it. See EXERCISES.md for the hands-on lab.")
