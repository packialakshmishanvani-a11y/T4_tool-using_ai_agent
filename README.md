# T4 — Tool-Using AI Agent

**MEGSYRA | Domain:** AI/ML & Generative AI | **Domain ID:** 26T-M2-AIML

## Aim
Develop a bounded AI agent that decides when to call allow-listed deterministic tools (`count_words`, `today_date`), processes tool results, and stops within a fixed step limit.

## Architecture
`Goal → model decision → allow-list validation → tool execution → result → final response`

## Project Structure
```text
.
├── agent.py
├── requirements.txt
├── .env.example
├── .gitignore
└── T4_tool-using_ai_agent.pdf
```

## Setup & Run
```bash
python -m venv .venv
# Activate the virtual environment, then:
pip install -r requirements.txt
# Set OPENAI_API_KEY in your environment
python agent.py
```
Example prompt: `Count the words in: 'AI agents can use tools safely.'`

## Expected Results
- Word-count requests call `count_words`.
- Date requests call `today_date`.
- Unknown tools are blocked by the allow-list.
- Agent stops after `max_steps` iterations.
