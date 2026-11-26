# Single ReAct Agent (`A2A/single_agent/`)

A single `create_react_agent` + `AgentExecutor` loop using the `hwchase17/react` prompt pulled from LangSmith Hub (`Client().pull_prompt(..., dangerously_pull_public_prompt=True)`).

---

## Files

- **`tools.py`** — Defines `tools_list = [duckduckgo_websearch, add_numbers]`:
  - `duckduckgo_websearch(query)` — live web search via `ddgs.DDGS`
  - `add_numbers(numbers)` — accepts a single string (`Action Input:` from `create_react_agent`) and parses JSON lists/dicts or comma-separated numbers
- **`agent_to_agent.py`** — Runs `executor_agent` (`verbose=True`, `handle_parsing_errors=True`, `max_iterations=8`) to look up France and India populations and sum them into a table.

---

## Run

From `Gen AI/` with `.venv` active:

```powershell
# Test the DuckDuckGo tool standalone
python .\A2A\single_agent\tools.py

# Run the ReAct agent
python .\A2A\single_agent\agent_to_agent.py
```
