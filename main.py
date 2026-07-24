import os
from dotenv import load_dotenv
import telebot
from config import BOT_TOKEN_ENV_KEY

# Подключаем хендлеры
from handlers.start import register_start_handler
from handlers.objects_menu import register_objects_menu_handlers
from handlers.add_object import register_add_object_handlers
from handlers.status_actions import register_status_actions_handlers
from handlers.export_report import register_export_report_handler

load_dotenv()
BOT_TOKEN = os.getenv(BOT_TOKEN_ENV_KEY)
if not BOT_TOKEN:
    raise ValueError("Не найден BOT_TOKEN в .env")

bot = telebot.TeleBot(BOT_TOKEN)

# Регистрируем все хендлеры
register_start_handler(bot)
register_objects_menu_handlers(bot)
register_add_object_handlers(bot)
register_status_actions_handlers(bot)
register_export_report_handler(bot)

if __name__ == "__main__":
    print("Бот запущен...")
    bot.polling(none_stop=True)
