# Responsible AI Assistant — Day 7 Demo Project

A small, **runnable AI application** that shows how to build an intelligent app the
*responsible* way. It is designed for the Day 7 topic:
**Responsible AI & Intelligent Software Engineering Practices.**

It runs **out of the box with no API key** (offline demo mode), and can optionally
use a real LLM (OpenAI) if you add a key. Students can unzip it, open it in VS Code,
and run it on their own desktops in minutes.

---

## What it demonstrates (mapped to Day 7 objectives)

| Day 7 objective | Where it lives in this project |
|---|---|
| Responsible AI principles & ethics | `src/responsible_ai.py` (safety checks, disclaimers, "I don't know") |
| Privacy & data security | `src/responsible_ai.py` (PII redaction) · `.env` for keys · `.gitignore` |
| AI-assisted development & code optimization | `EXERCISES.md` (guided AI-assisted refactor task) |
| Testing, debugging & evaluation | `src/evaluation.py` + `tests/` (pytest) |
| Industry best practices | Clean structure, env config, docs, tests, logging |

---

## 1. Prerequisites

- **Python 3.9 or newer** (`python --version`)
- A terminal (Command Prompt / PowerShell / macOS Terminal) and VS Code (recommended)

## 2. Setup (one time)

```bash
# 1) go into the project folder
cd responsible-ai-app

# 2) create and activate a virtual environment
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS / Linux:
source venv/bin/activate

# 3) install dependencies
pip install -r requirements.txt
```

## 3. Run the app (offline — no key needed)

```bash
streamlit run app.py
```

Your browser opens at `http://localhost:8501`. Type a question and watch the
**Responsible-AI checks** panel on the right.

> Tip (Windows): you can also just double-click **run.bat**.
> Tip (macOS/Linux): run **./run.sh**.

## 4. (Optional) Use a real AI model

```bash
# copy the example env file and add your key
cp .env.example .env          # Windows: copy .env.example .env
# then edit .env and paste your key:
# OPENAI_API_KEY=sk-...
pip install openai            # only needed for real mode
```

Restart the app — it now calls the real model. Without a key it stays in safe offline demo mode.

## 5. Run the tests (evaluation & safety)

```bash
pytest -v
```

You should see the safety, privacy, and evaluation tests pass. This is how we
**test and evaluate** an AI-enabled app.

---

## Project structure

```
responsible-ai-app/
├── app.py                  # Streamlit UI (the running application)
├── requirements.txt        # dependencies
├── .env.example            # template for secrets (copy to .env)
├── .gitignore              # keeps secrets & junk out of git
├── run.bat / run.sh        # one-click run helpers
├── README.md               # this file
├── EXERCISES.md            # the hands-on lab tasks for students
├── data/
│   └── knowledge.md        # small knowledge base for grounded answers
├── src/
│   ├── config.py           # settings & mode detection
│   ├── llm_client.py       # LLM wrapper (offline mock + real OpenAI)
│   ├── responsible_ai.py   # guardrails: validation, safety, PII redaction, disclaimer
│   └── evaluation.py       # scores a response for quality & reliability
└── tests/
    ├── test_responsible_ai.py
    └── test_evaluation.py
```

## For the instructor — live demo ideas

- Open `src/responsible_ai.py`, add a new word to `UNSAFE_PATTERNS`, save, and show
  the app now refusing it.
- Type an email or phone number into the app and show it being **redacted** before
  it ever reaches the model.
- Break a test on purpose (e.g., change the redaction regex) and run `pytest` to
  show the failure, then fix it — a live **debugging** demo.

See **EXERCISES.md** for the full hands-on lab.
