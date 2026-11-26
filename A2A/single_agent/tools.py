import json
import re
from ddgs import DDGS
from langchain_core.tools import tool


@tool
def add_numbers(numbers: str) -> str:
    """Add numbers passed as comma-separated text (e.g. '10, 20') or JSON (e.g. '{"a": 10, "b": 20}')."""
    try:
        parsed = json.loads(numbers.strip())
        values = parsed.values() if isinstance(parsed, dict) else parsed
        total = sum(float(n) for n in values)
    except (json.JSONDecodeError, TypeError, ValueError):
        cleaned = re.sub(r"(?<=\d),(?=\d{3}\b)", "", numbers)
        total = sum(float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", cleaned))
    return str(int(total)) if total.is_integer() else str(total)

@tool
def duckduckgo_websearch(query:str)->str:
    """Search the web using duckduckgo and returns the top results"""
    try:
        results=DDGS().text(query,max_results=3)
        if not results:
            return f"No results found for the {query}"
        return "\n\n".join(
            f"- {r.get('title', '')}: {r.get('body', '')} ({r.get('href', '')})"
            for r in results
        )
    except Exception as e:
        return f"DuckDuckGo search error:{e}"

tools_list=[duckduckgo_websearch,add_numbers]


if __name__=="__main__":
    result=duckduckgo_websearch.invoke("latest news in india")
    print(result)