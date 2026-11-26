from pathlib import Path
from dotenv import load_dotenv
from langchain_classic.agents import AgentExecutor, create_react_agent
from langchain_groq import ChatGroq
from langsmith import Client
from tools import tools_list

load_dotenv(Path(__file__).resolve().parents[1] / ".env")
react_prompt = Client().pull_prompt(
    "hwchase17/react",
    dangerously_pull_public_prompt=True,
)

llm = ChatGroq(
    model="qwen/qwen3.8-27b",
    temperature=0,
    max_retries=3,
    max_tokens=1200,
)
agent_react = create_react_agent(
    llm=llm,
    tools=tools_list,
    prompt=react_prompt,
)

executor_agent = AgentExecutor(
    agent=agent_react,
    tools=tools_list,
    verbose=True,
    handle_parsing_errors=True,
    max_iterations=8,
)

if __name__ == "__main__":
    response = executor_agent.invoke({"input": "What is the population of France? and the poplation of india and add both countries poplation also give me in tabular format"})
    print(response["output"])


