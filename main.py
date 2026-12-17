import logging

from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
)

from bot.config import BOT_TOKEN
from bot import handlers

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)


def main() -> None:
    if not BOT_TOKEN:
        raise SystemExit(
            "Не задан BOT_TOKEN. Создай .env и вставь токен от @BotFather."
        )
    try:
        app = Application.builder().token(BOT_TOKEN).build()
        app.add_handler(CommandHandler("start", handlers.start))
        app.add_handler(CommandHandler("help", handlers.help_cmd))
        app.add_handler(CommandHandler("base", handlers.set_base))
        app.add_handler(CommandHandler("target", handlers.set_target))
        app.add_handler(CommandHandler("now", handlers.now_cmd))
        app.add_handler(CommandHandler("graph", handlers.graph_cmd))
        app.add_handler(CommandHandler("settings", handlers.settings_cmd))
        app.add_handler(
            MessageHandler(filters.TEXT & ~filters.COMMAND, handlers.text_handler)
        )
        app.run_polling()
    except Exception as exc:
        logging.exception("Критическая ошибка запуска бота: %s", exc)


if __name__ == "__main__":
    main()