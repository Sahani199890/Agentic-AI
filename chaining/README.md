# LCEL Chaining Patterns (`chaining/`)

Examples of composing prompts, Groq LLMs (`qwen/qwen3.8-27b`), and parsers using **LangChain Expression Language (LCEL)**.

---

## Files

| File | Pattern | Key Concepts |
|---|---|---|
| `sequencial_chain.py` | **Sequential + Batch** | `ChatPromptTemplate \| llm \| StrOutputParser` and parallel input execution via `chain.batch(prompts)` |
| `parallel_chain.py` | **Parallel (`RunnableParallel`)** | Runs `explain_chain`, `questions_chain`, and `summarize_chain` concurrently on the same `{topic}` |
| `branching_chain.py` | **Conditional Routing** | Classifies intent with `RouteIntent` Pydantic structured output, preserves input with `RunnablePassthrough.assign(...)`, routes via `RunnableBranch`, and prints the graph (`get_graph().print_ascii()`) |
| `hierarchial_chain.py` | **Hierarchical (3 Levels)** | Level 3 sequential `qa_subchain` inside Level 2 `RunnableParallel` (`team_layer`), synthesized by Level 1 `manager_prompt` into a study guide |

---

## Run

From `Gen AI/` with `.venv` active:

```powershell
python .\chaining\sequencial_chain.py
python .\chaining\parallel_chain.py
python .\chaining\branching_chain.py
python .\chaining\hierarchial_chain.py
```
