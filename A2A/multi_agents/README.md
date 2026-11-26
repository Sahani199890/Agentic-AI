# Multi-Agent A2A Orchestration (`A2A/multi_agents/`)

Implements the **Supervisor / Coordinator** multi-agent pattern where a top-level Coordinator Agent delegates subtasks to specialized ReAct agents wrapped as `@tool` functions.

---

## Architecture

```text
          ┌───────────────────────┐
          │   coordinator_agent   │  (only sees A2A bridge tools)
          └───────────┬───────────┘
           ┌──────────┴──────────┐
           ▼                     ▼
┌─────────────────────┐ ┌─────────────────────┐
│   research_agent    │ │     math_agent      │
│ [duckduckgo_websearch] │ │   [add_numbers]     │
└─────────────────────┘ └─────────────────────┘
```

---

## Files

- **`tools.py`** — Low-level tools (`duckduckgo_websearch`, `add_numbers`).
- **`agents.py`** —
  - Loads `Gen AI/.env` and pulls `hwchase17/react` via `langsmith.Client`.
  - Configures `ChatGroq(model="qwen/qwen3.8-27b", temperature=0, max_tokens=300, max_retries=6)` to stay within Groq's OTPM limit.
  - Defines `build_react_agent(...)`, specialist agents (`research_agent`, `math_agent`), A2A `@tool` bridges (`ask_research_agent`, `ask_math_agent`), and `coordinator_agent`.
- **`main.py`** — Invokes `coordinator_agent` to research France and India populations, compute their sum via `math_agent`, and output a Markdown table.

---

## Run

From `Gen AI/` (or inside `Gen AI/A2A/multi_agents/` with `.venv` active):

```powershell
python .\A2A\multi_agents\main.py
```
