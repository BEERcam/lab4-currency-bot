from datetime import date, timedelta

from telegram import KeyboardButton, ReplyKeyboardMarkup, Update
from telegram.ext import ContextTypes

from bot.api import get_latest
from bot.storage import get_user, set_user

MAIN_KEYBOARD = ReplyKeyboardMarkup(
    [
        [KeyboardButton("Курс сейчас"), KeyboardButton("Мои настройки")],
        [KeyboardButton("График за 30 дней"), KeyboardButton("Помощь")],
    ],
    resize_keyboard=True,
)


def _format_rates(data: dict) -> str:
    base = data.get("base")
    day = data.get("date")
    rates = data.get("rates", {})
    lines = [f"Курсы на {day} (база: {base}):"]
    for code, value in rates.items():
        lines.append(f"1 {base} = {value:.4f} {code}")
    return "\n".join(lines)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Привет! Я бот курсов валют.\n"
        "Укажи базовую валюту: /base USD\n"
        "И целевую: /target RUB\n"
        "Потом нажми «Курс сейчас».",
        reply_markup=MAIN_KEYBOARD,
    )


async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "/base <код> — базовая валюта (например, USD)\n"
        "/target <код> — целевая валюта (например, RUB)\n"
        "/now — курс сейчас\n"
        "/graph — график за 30 дней\n"
        "/settings — текущие настройки"
    )


async def set_base(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not context.args:
        await update.message.reply_text("Использование: /base USD")
        return
    code = context.args[0].upper()
    set_user(update.effective_user.id, "base", code)
    await update.message.reply_text(f"Базовая валюта сохранена: {code}")


async def set_target(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not context.args:
        await update.message.reply_text("Использование: /target RUB")
        return
    code = context.args[0].upper()
    set_user(update.effective_user.id, "target", code)
    await update.message.reply_text(f"Целевая валюта сохранена: {code}")


async def now_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = get_user(update.effective_user.id)
    base = user.get("base", "EUR")
    target = user.get("target", "RUB")
    data = get_latest(base, target)
    if not data:
        await update.message.reply_text(
            "Не удалось получить курсы. Проверьте коды валют."
        )
        return
    await update.message.reply_text(_format_rates(data))


async def graph_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Заглушка вместо графика: показывает текущий курс."""
    user = get_user(update.effective_user.id)
    base = user.get("base", "USD")
    target = user.get("target", "RUB")
    data = get_latest(base, target)
    if not data:
        await update.message.reply_text("Не удалось получить курс.")
        return
    rate = data["rates"].get(target)
    await update.message.reply_text(
        f"Курс {base}/{target}: {rate:.4f} (на {data['date']})"
    )


async def settings_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = get_user(update.effective_user.id)
    if not user:
        await update.message.reply_text("Настройки пусты.")
        return
    await update.message.reply_text(
        f"База: {user.get('base', 'EUR')}\n"
        f"Цель: {user.get('target', 'RUB')}"
    )


async def text_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = (update.message.text or "").strip()
    if text == "Курс сейчас":
        await now_cmd(update, context)
    elif text == "График за 30 дней":
        await graph_cmd(update, context)
    elif text == "Мои настройки":
        await settings_cmd(update, context)
    elif text == "Помощь":
        await help_cmd(update, context)
    else:
        await update.message.reply_text(
            "Не понял команду. Напиши /help."
        )