# SaudiGPT

SaudiGPT is a local full-stack prototype for running specialized AI agents through a Flask API and a static web UI.

## What Is Included

- Flask API server with agent execution endpoints
- Multi-agent backend (`support`, `analyst`, `email`, `writer`, `sales`, `hr`)
- AI provider support via environment variables:
  - `GROQ_API_KEY`
- Static frontend pages under `outline/` (home, marketplace/chat, auth, pricing, payment)
- MCP tool classes for simulated database, email, and analytics operations

## Project Structure

```text
SaudiGPT/
  api_server.py
  quickstart.py
  validate.py
  requirements.txt
  agents/
    gemini_agents.py
    core/agent.py
    mcp_servers/mcps.py
  outline/
    index.html
    marketplace.html
    login.html
    signup.html
    subscription.html
    payment.html
    styles.css
    scripts/app.js
```

## Requirements

- Python 3.10+
- pip

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run Locally

1. Start API server:

```bash
python api_server.py
```

2. In another terminal, serve static files:

```bash
python -m http.server 8000
```

3. Open:

- Frontend home: `http://localhost:8000/outline/index.html`
- Marketplace/chat: `http://localhost:8000/outline/marketplace.html`
- API health: `http://localhost:5000/health`

## AI Provider Configuration

Set the API key before running agent requests:

```bash
# PowerShell examples
$env:GROQ_API_KEY="your_key_here"
```

Optional model overrides:

- `GROQ_MODEL` (default: `llama-3.1-8b-instant`)

## Main API Endpoints

- `GET /health`
- `GET /api/agents`
- `GET /api/agents/<agent_id>`
- `POST /api/agents/<agent_id>/run`
- `POST /api/agents/<agent_id>/deploy`
- `GET /api/agents/deployed`
- `GET /api/executions`
- `GET /api/executions/<execution_id>`
- `GET /api/dashboard`
- `GET /api/status`
- `POST /api/mcp/<mcp_type>/execute`

## Notes

- This repository contains legacy AgentOS references in some scripts/docs (`quickstart.py`, `validate.py`, parts of `agents/`).
- A detailed codebase status and known issues list is in `PROJECT_STATUS.md`.




