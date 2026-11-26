# Agents & Agent-to-Agent Orchestration (`A2A/`)

Progressive examples moving from a **single ReAct agent** to **Multi-Agent (Supervisor/Coordinator) Orchestration** using LangChain, `hwchase17/react` from LangSmith Hub, and DuckDuckGo (`ddgs`).

---

## Subfolders

| Folder | Architecture | Summary |
|---|---|---|
| [`single_agent/`](./single_agent/README.md) | **Single ReAct Agent** | One `AgentExecutor` using `duckduckgo_websearch` and `add_numbers` directly |
| [`multi_agents/`](./multi_agents/README.md) | **Multi-Agent (A2A) Orchestration** | `coordinator_agent` delegates dynamically to `research_agent` and `math_agent` via `@tool` bridges |

---

## Run

From `Gen AI/` with `.venv` active:

```powershell
# Single ReAct agent
python .\A2A\single_agent\agent_to_agent.py

# Multi-Agent Coordinator + Specialists
python .\A2A\multi_agents\main.py
```
