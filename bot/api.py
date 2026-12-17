import requests

from bot.config import API_URL


def get_latest(base: str = "USD", symbols: str | None = None) -> dict | None:
    try:
        resp = requests.get(f"{API_URL}/{base}", timeout=10)
        resp.raise_for_status()
        data = resp.json()
        if data.get("result") != "success":
            return None
        rates = data.get("rates", {})
        if symbols:
            rates = {s: rates[s] for s in symbols.split(",") if s in rates}
        return {
            "base": data.get("base_code", base),
            "date": data.get("time_last_update_utc", ""),
            "rates": rates,
        }
    except (requests.RequestException, ValueError, KeyError):
        return None


def get_currencies() -> dict[str, str] | None:
    try:
        resp = requests.get("https://open.er-api.com/v6/latest/USD", timeout=10)
        resp.raise_for_status()
        data = resp.json()
        if data.get("result") != "success":
            return None
        return {code: code for code in data.get("rates", {})}
    except (requests.RequestException, ValueError):
        return None