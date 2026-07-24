from telebot import types
from keyboards.keyboards import main_menu_keyboard

def register_start_handler(bot):
    @bot.message_handler(commands=["start"])
    def send_welcome(message):
        bot.send_message(
            message.chat.id,
            "Привет! Я бот для учёта объектов монтажа мусоропроводов.\nВыберите пункт меню:",
            reply_markup=main_menu_keyboard(),
        )
