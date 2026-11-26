# Gen AI Learning — LangChain, Tools & Multi-Agent Orchestration

Hands-on Python examples progressing from **LCEL chaining** to **custom tool calling** and **ReAct / Multi-Agent (A2A) orchestration** using LangChain, Groq (`qwen/qwen3.8-27b`), and DuckDuckGo (`ddgs`).

---

## Folder Structure

```text
Gen AI/
├── chaining/                  # LCEL composition patterns
│   ├── sequencial_chain.py    # Prompt | LLM | Parser + batching
│   ├── parallel_chain.py      # RunnableParallel fan-out
│   ├── branching_chain.py     # Pydantic classification + RunnableBranch + ASCII graph
│   └── hierarchial_chain.py   # 3-level nested sub-chains + ASCII graph
├── tool/                      # Native tool binding & ReAct loop from scratch
│   ├── tool_creation.py       # @tool definitions + live HTTPS Frankfurter currency API
│   └── tool_calling.py        # llm.bind_tools() multi-step ToolMessage loop
└── A2A/                       # ReAct agents & Multi-Agent Orchestration
    ├── single_agent/          # Single ReAct agent using Hub prompt + DuckDuckGo + math
    └── multi_agents/          # Coordinator Agent delegating to Research & Math Agents
```

---

## Setup

Run these commands inside the `Gen AI` folder:

1. **Create and activate a virtual environment**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\activate
   ```

2. **Install dependencies**
   ```powershell
   pip install -r requirements.txt
   ```

3. **Configure environment variables**
   Copy `.env.example` to `.env` and add your Groq API key:
   ```powershell
   Copy-Item .env.example .env
   ```
   ```dotenv
   GROQ_API_KEY=your_groq_api_key_here
   ```

---

## Quick Run Commands

From inside `Gen AI` (with `.venv` activated):

```powershell
# 1. Chaining
python .\chaining\sequencial_chain.py
python .\chaining\parallel_chain.py
python .\chaining\branching_chain.py
python .\chaining\hierarchial_chain.py

# 2. Custom Tools & Agent Loop
python .\tool\tool_calling.py

# 3. Single ReAct Agent
python .\A2A\single_agent\agent_to_agent.py

# 4. Multi-Agent Orchestration (Coordinator -> Research + Math Agents)
python .\A2A\multi_agents\main.py
```

---

## Subfolder Guides
- [Chaining README](./chaining/README.md)
- [Tool Calling README](./tool/README.md)
- [A2A & Agents README](./A2A/README.md)
