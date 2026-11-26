import json
import re
from ddgs import DDGS
from langchain_core.tools import tool


@tool
def duckduckgo_websearch(query: str) -> str:
    """Search the web using DuckDuckGo and return the top 3 results."""
    try:
        results = DDGS().text(query, max_results=3)
        if not results:
            return f"No results found for '{query}'."
        return "\n\n".join(
            f"- {r.get('title', '')}: {r.get('body', '')} ({r.get('href', '')})"
            for r in results
        )
    except Exception as exc:
        return f"DuckDuckGo search error: {exc}"


@tool
def add_numbers(numbers: str) -> str:
    """Add numbers passed as comma-separated text (e.g. '10, 20') or JSON (e.g. '["10", "20"]')."""
    try:
        parsed = json.loads(numbers.strip())
        values = parsed.values() if isinstance(parsed, dict) else parsed
        total = sum(float(n) for n in values)
    except (json.JSONDecodeError, TypeError, ValueError):
        cleaned = re.sub(r"(?<=\d),(?=\d{3}\b)", "", numbers)
        values = [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", cleaned)]
        if not values:
            return f"Could not find any numbers in '{numbers}'."
        total = sum(values)
    return str(int(total)) if total.is_integer() else str(total)
