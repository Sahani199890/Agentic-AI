# from pathlib import Path
# from dotenv import load_dotenv
# from langchain_classic.agents import AgentExecutor, create_react_agent
# from langchain_core.prompts import PromptTemplate
# from langchain_core.tools import tool
# from langchain_groq import ChatGroq
# from langsmith import Client

# from tools import add_numbers, duckduckgo_websearch

# # Load day1/.env regardless of where the script is invoked from
# load_dotenv(Path(__file__).resolve().parents[2] / ".env")

# llm = ChatGroq(
#     model="qwen/qwen3.8-27b",
#     temperature=0,
#     max_retries=3,
#     max_tokens=512,
# )

# base_react_prompt = Client().pull_prompt(
#     "hwchase17/react",
#     dangerously_pull_public_prompt=True,
# )


# def build_react_agent(role: str, tools: list, max_iterations: int = 6) -> AgentExecutor:
#     """Create a ReAct AgentExecutor with a role prefix on top of the Hub ReAct template."""
#     prompt = PromptTemplate.from_template(f"{role}\n\n{base_react_prompt.template}")
#     agent = create_react_agent(llm=llm, tools=tools, prompt=prompt)
#     return AgentExecutor(
#         agent=agent,
#         tools=tools,
#         verbose=True,
#         handle_parsing_errors=True,
#         max_iterations=max_iterations,
#     )


# # --- Specialist Agents ---
# research_agent = build_react_agent(
#     role=(
#         "You are a Web Research Agent. Use duckduckgo_websearch to find accurate facts and numbers. "
#         "As soon as a search result contains a clear number or answer, stop searching and give your Final Answer. "
#         "Only retry with a simpler query if a search returns no results."
#     ),
#     tools=[duckduckgo_websearch],
#     max_iterations=4,
# )

# math_agent = build_react_agent(
#     role=(
#         "You are a Math Agent. Always use the add_numbers tool to compute sums accurately "
#         "and return the exact result."
#     ),
#     tools=[add_numbers],
#     max_iterations=4,
# )


# # --- Agent-to-Agent (A2A) Tool Bridges ---
# @tool
# def ask_research_agent(query: str) -> str:
#     """Delegate web research and fact-finding tasks to the Research Agent."""
#     print(f"\n[A2A] Coordinator -> Research Agent: {query}")
#     return research_agent.invoke({"input": query})["output"]


# @tool
# def ask_math_agent(task: str) -> str:
#     """Delegate arithmetic addition tasks to the Math Agent."""
#     print(f"\n[A2A] Coordinator -> Math Agent: {task}")
#     return math_agent.invoke({"input": task})["output"]


# # --- Top-Level Coordinator Agent ---
# coordinator_agent = build_react_agent(
#     role=(
#         "You are a Coordinator Agent managing two specialist agents: Research Agent and Math Agent. "
#         "Break requests into subtasks and delegate web lookups to ask_research_agent and addition to "
#         "ask_math_agent. Give each agent clear, self-contained instructions, then combine their outputs."
#     ),
#     tools=[ask_research_agent, ask_math_agent],
#     max_iterations=8,
# )




from dotenv import load_dotenv
from pathlib import Path
from langchain_classic.agents import create_react_agent, AgentExecutor
from langchain_core.prompts import PromptTemplate
from langchain_core.tools import tool
from langchain_groq import ChatGroq
from langsmith import Client
from tools import add_numbers, duckduckgo_websearch

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

llm = ChatGroq(model="qwen/qwen3.8-27b", temperature=0, max_tokens=300, max_retries=6)

base_prompt=Client().pull_prompt("hwchase17/react", dangerously_pull_public_prompt=True,)

def build_react_agent(role:str, tools:list, max_iterations=6):
    """Create a ReAct AgentExecutor with a role prefix on top of the Hub ReAct template."""
    prompt=PromptTemplate.from_template(f"{role}\n\n{base_prompt.template}")
    agent=create_react_agent(llm, tools, prompt)
    return AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,
        handle_parsing_errors=True,
        max_iterations=max_iterations,
    )

# --- Specialist Agents ---
research_agent = build_react_agent(
    role=(
        "You are a Web Research Agent. Use duckduckgo_websearch to find accurate facts and numbers. "
        "As soon as a search result contains a clear number or answer, stop searching and give your Final Answer. "
        "Only retry with a simpler query if a search returns no results."
    ),
    tools=[duckduckgo_websearch],
    max_iterations=4,
)

math_agent = build_react_agent(
    role=(
        "You are a Math Agent. Always use the add_numbers tool to compute sums accurately "
        "and return the exact result."
    ),
    tools=[add_numbers],
    max_iterations=4,
)


@tool
def ask_research_agent(query: str) -> str:
    """Delegate web research and fact-finding tasks to the Research Agent."""
    return research_agent.invoke({"input": query})["output"]


@tool
def ask_math_agent(task: str) -> str:
    """Delegate arithmetic addition tasks to the Math Agent."""
    return math_agent.invoke({"input": task})["output"]


coordinator_agent=build_react_agent(
    role=(
        "You are a Coordinator Agent managing two specialist agents: Research Agent and Math Agent. "
        "Break requests into subtasks and delegate web lookups to ask_research_agent and addition to "
        "ask_math_agent. Give each agent clear, self-contained instructions, then combine their outputs."
    ),
    tools=[ask_research_agent, ask_math_agent],
    max_iterations=8,
)