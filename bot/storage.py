import json
import os
from typing import Any

from bot.config import SETTINGS_FILE


def _load() -> dict[str, dict[str, Any]]:
    if not os.path.exists(SETTINGS_FILE):
        return {}
    try:
        with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return {}


def _save(data: dict[str, dict[str, Any]]) -> None:
    try:
        with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except OSError as exc:
        print(f"Не удалось сохранить настройки: {exc}")


def get_user(user_id: int) -> dict[str, Any]:
    return _load().get(str(user_id), {})


def set_user(user_id: int, key: str, value: Any) -> None:
    data = _load()
    user = data.setdefault(str(user_id), {})
    user[key] = value
    _save(data)