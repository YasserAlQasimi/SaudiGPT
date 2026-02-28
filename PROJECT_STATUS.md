# SaudiGPT Project Status

This file summarizes the current implementation after reviewing the repository files.

## Current Architecture

## Backend

- `api_server.py` provides Flask + CORS REST endpoints for:
  - listing agents
  - running/deploying agents
  - execution history
  - dashboard/status
  - direct MCP execution
- Agents are loaded from `agents/gemini_agents.py`.
- Agent runtime uses Groq (`GROQ_API_KEY`).

## Agent Layer

- Active agent implementation: `agents/gemini_agents.py`
- Legacy/deprecated base class: `agents/core/agent.py`
- Agent IDs currently available:
  - `support`
  - `analyst`
  - `email`
  - `writer`
  - `sales`
  - `hr`

## MCP Layer

- `agents/mcp_servers/mcps.py` defines:
  - `DatabaseMCP`
  - `EmailMCP`
  - `AnalyticsMCP`

## Frontend

- Static pages in `outline/`:
  - `index.html`
  - `marketplace.html`
  - `login.html`
  - `signup.html`
  - `subscription.html`
  - `payment.html`
- Shared styling: `outline/styles.css`
- Client-side script: `outline/scripts/app.js`

## Known Gaps And Inconsistencies

These are present in the current codebase and can cause runtime or validation failures:

1. Undefined MCP instances in API server
- `api_server.py` uses `db_mcp`, `email_mcp`, `analytics_mcp` in `/api/mcp/<mcp_type>/execute`
- These objects are never instantiated in that file.

2. Legacy imports that do not exist
- `agents/__init__.py` imports `available_agents`, but that module is not in `agents/`.
- `validate.py` also imports `available_agents`.

3. References to missing files
- `validate.py` and `quickstart.py` reference files not present in repo:
  - `dashboard.html`
  - `PLATFORM_SETUP.md`
  - `PLATFORM_COMPLETE.md`
  - `agents/available_agents.py`
  - `agents/run_demo.py`
  - `agents/README.md`
  - `outline/playground.html`

4. Bug in `agents/QUICKSTART.py`
- It creates `weather_bot` but calls `agent.run(task)` instead of `weather_bot.run(task)`.

## Recommended Next Fixes

1. Instantiate MCP objects in `api_server.py` and import MCP classes.
2. Replace legacy `available_agents` imports with `gemini_agents`.
3. Update `quickstart.py` and `validate.py` to current file layout.
4. Add or remove references to `playground.html` consistently.

## Quick Verification Checklist

- `python -m pip install -r requirements.txt`
- `python api_server.py`
- `python -m http.server 8000`
- Open:
  - `http://localhost:8000/outline/index.html`
  - `http://localhost:5000/health`
  - `http://localhost:5000/api/agents`
