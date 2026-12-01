# IT Management Copilot (ITMC)

## Overview
An AI-assisted IT operations and project management web application for IT managers and CIOs. Fragmented operational data makes prioritization and reporting difficult. ITMC consolidates project and incident records, calculates operational KPIs, and provides a natural-language management assistant.

## Features
- Dashboard with live database-derived KPIs and charts
- Create and update IT projects and incidents
- Grounded AI management questions and executive reports via OpenAI API
- Downloadable Markdown reports
- Offline deterministic briefing (not AI)
- Synthetic sample records, initialized automatically

## Technology and architecture
Python, Streamlit (UI and application layer), SQLite (persistent storage), Pandas (analytics), OpenAI API (LLM), GitHub (version control). The app queries SQLite, computes metrics locally, and sends operational context and a question to the model when configured. The assistant is advisory only; record updates are explicit form actions.

## Setup (Windows / macOS / Linux)
Install Python 3.11 or 3.12. In a terminal in this folder:

```sh
python -m venv .venv
```
Activate on Windows PowerShell: `.venv\\Scripts\\Activate.ps1` (use Command Prompt `.venv\\Scripts\\activate.bat` if needed). On macOS/Linux: `source .venv/bin/activate`.

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
Open the local URL printed in the terminal (normally http://localhost:8501).

## Enable real AI
Copy `.env.example` to `.env` and set `OPENAI_API_KEY` to your own API key. Obtain a key from https://platform.openai.com/api-keys. API usage may cost money and is separate from ChatGPT subscriptions. Optionally change `OPENAI_MODEL` to a model available in your account. Restart the application. Never commit `.env` or put confidential data into this demo. Data supplied to the live model is transmitted to the API provider.

## Demo
1. Open Dashboard and review the four KPIs.
2. Add a project or update its status; verify the dashboard changes.
3. Create a critical incident and review its impact on the dashboard.
4. Ask Copilot which issues require attention and check cited record IDs.
5. Generate and download a CIO report.

## Testing
Run `python -m unittest discover -s tests -v`. The tests cover database initialization and deterministic KPI/report logic. Live API behavior requires an API key and separate manual testing.

## GitHub submission
Create an empty repository named `it-management-copilot` at https://github.com/new. Extract the ZIP, then upload the contents of this folder (not the ZIP itself), including README.md, app.py, core.py, requirements.txt, tests and presentation. Do not upload .env or itmc.db. Verify the README displays, and submit your actual repository URL. Add real screenshots and update the slides after running the app. If using a private repository, grant your instructor access.

## Limitations and future work
Educational single-user prototype, not production-ready: no authentication, SLA telemetry, external ITSM integration, predictive model or autonomous actions. Future work: role-based access, Jira/ServiceNow integration, audit trail, asset management, and evaluation of AI outputs. AI can make mistakes; verify recommendations against records.
