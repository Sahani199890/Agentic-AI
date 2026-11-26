# Custom Tools & Multi-Step Tool Calling (`tool/`)

Demonstrates defining LangChain `@tool` functions (including an external HTTPS API call) and running a manual **ReAct tool-calling loop** with `llm.bind_tools(tools)`.

---

## Files

- **`tool_creation.py`** — Defines and exports `tools = [add_numbers, get_study_tip, convert_currency, multiply_numbers]`:
  - `add_numbers(a, b)` & `multiply_numbers(a, b)` — arithmetic helpers
  - `get_study_tip(topic)` — lookup helper for AI engineering topics
  - `convert_currency(amount, from_currency, to_currency)` — live HTTPS call to `https://api.frankfurter.app/latest` with timeout and error handling
- **`tool_calling.py`** — Binds `tools` to `ChatGroq` (`temperature=0`) and executes a bounded multi-step loop (`max_steps = 5`) sending `ToolMessage` results back to the LLM until no `tool_calls` remain.

---

## Run

From `Gen AI/` with `.venv` active:

```powershell
python .\tool\tool_calling.py
```
