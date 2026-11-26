import requests
from langchain_core.tools import tool


@tool
def add_numbers(a: float, b: float) -> float:
    """Add two integers together and return the sum."""
    return a + b
@tool
def multiply_numbers(a:float,b:float)->float:
    """Multiply two integers together and return the product."""
    return a*b

@tool
def get_study_tip(topic: str) -> str:
    """Return a short study tip for a given AI engineering topic."""
    tips = {
        "mcp": "Build one small stdio server first, then inspect tool_calls in LangChain.",
        "rag": "Always inspect retrieved chunks before tuning the final prompt.",
        "lcel": "Trace the dict keys flowing between each | step.",
    }
    return tips.get(topic.lower(), f"Practice {topic} by building a 30-line working script.")


@tool
def convert_currency(amount: float, from_currency: str, to_currency: str) -> str:
    """Convert an amount between two currencies using live HTTPS exchange rates (e.g., USD to INR)."""
    base = from_currency.strip().upper()
    target = to_currency.strip().upper()

    if base == target:
        return f"{amount} {base} = {amount:.2f} {target} (rate: 1.0)"

    try:
        resp = requests.get(
            "https://api.frankfurter.app/latest",
            params={"amount": amount, "from": base, "to": target},
            timeout=10,
        )
        resp.raise_for_status()
        data = resp.json()
        converted = data["rates"][target]
        date = data.get("date", "latest")
        rate = converted / amount if amount else 0
        return f"{amount} {base} = {converted:.2f} {target} (rate: 1 {base} = {rate:.4f} {target}, as of {date})"
    except requests.RequestException as exc:
        return f"Currency API request failed: {exc}"
    except (KeyError, ValueError, TypeError) as exc:
        return f"Unexpected currency API response: {exc}"


tools = [add_numbers, get_study_tip, convert_currency,multiply_numbers]