from pathlib import Path
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, ToolMessage
from langchain_groq import ChatGroq
from tool_creation import tools


load_dotenv(Path(__file__).resolve().parents[1]/".env")


tools_by_name={t.name : t for t in tools}

# print(tools_by_name)

llm=ChatGroq(model="qwen/qwen3.8-27b",temperature=0)

llm_with_tools=llm.bind_tools(tools)

messages = [HumanMessage(content="Whats the INR of 185 dollars and add 139 euro adn add 177 rupees")]
ai_msg = llm_with_tools.invoke(messages)
messages.append(ai_msg)

max_steps = 5
for _ in range(max_steps):
    ai_msg = llm_with_tools.invoke(messages)
    if not ai_msg.tool_calls:
        print("\nFinal Answer:\n", ai_msg.content)
        break
    messages.append(ai_msg)
    for call in ai_msg.tool_calls:
        print(call["name"], call["args"])
        try:
            result = tools_by_name[call["name"]].invoke(call["args"])
        except Exception as exc:
            result = f"Tool error: {exc}"
        messages.append(ToolMessage(content=str(result), tool_call_id=call["id"]))
final = llm_with_tools.invoke(messages)
print(final.content)