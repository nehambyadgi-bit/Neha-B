# Hands-On Lab — Day 7 (Responsible AI & Software Engineering Practices)

Each task maps to a Day 7 hands-on objective. Do them in order. You only need the
offline mode (no API key) for all of them.

---

## Lab 1 — Evaluate AI-generated responses for quality & reliability
**Goal:** understand how we judge an answer instead of trusting it blindly.

1. Run the app: `streamlit run app.py`.
2. Ask 3 questions: one answered by the knowledge base, one partly related, and one
   totally unrelated.
3. Look at the **Answer evaluation** panel and note the score and which checks pass.
4. Open `src/evaluation.py`. Add one new check (e.g., `no_all_caps`) and re-run.

**Deliverable:** a short note on which answers scored low and why.

---

## Lab 2 — Apply AI-assisted debugging & code optimization
**Goal:** practise fixing and improving code (with or without an AI helper).

1. Open `src/responsible_ai.py`. **Introduce a bug** on purpose: change the email
   regex so it no longer matches, and save.
2. Run `pytest -v`. Watch `test_email_is_redacted` **fail** — read the message.
3. Fix the regex so the test passes again. (If you use an AI assistant, paste the
   failing test + code and ask it to explain the fix — then verify it yourself.)
4. **Optimize:** make `redact_pii` return the list of what it redacted, without
   breaking any test.

**Deliverable:** all tests passing (`pytest` green) after your fix.

---

## Lab 3 — Test an AI-enabled app for accuracy & performance
**Goal:** grow the automated test suite.

1. In `tests/`, add `test_app_flow.py` with a test that:
   - sends a normal question through `redact_pii` + `evaluate_response`, and
   - asserts the score is above 0.6.
2. Add an **edge-case** test: a very long input should be rejected by
   `validate_input`.
3. Run `pytest -v` and make everything pass.

**Deliverable:** at least 2 new passing tests.

---

## Lab 4 — Implement responsible-AI practices in the app
**Goal:** extend the guardrails.

Pick **two** of the following and implement them:
- Add a new unsafe pattern to `UNSAFE_PATTERNS` and prove the app now refuses it.
- Add redaction for a new PII type (e.g., a PAN/passport format).
- Add a visible **"human review needed"** flag when the evaluation score is low.
- Show the **redacted** version of the user's question in the UI, so users can see
  what was hidden before sending.

**Deliverable:** a 1-minute demo of your new responsible-AI feature.

---

## Stretch goal
Swap the offline demo for a real model by adding an `OPENAI_API_KEY` to `.env`,
then repeat Lab 1 and compare answer quality between offline and online modes.
