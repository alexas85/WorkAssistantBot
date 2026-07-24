from telebot import types
from config import STATUS_EMOJI, STATUS_LABELS

def main_menu_keyboard():
    markup = types.InlineKeyboardMarkup(row_width=1)
    btn = types.InlineKeyboardButton("🏗️ Объекты", callback_data="menu_objects")
    markup.add(btn)
    return markup

def objects_submenu_keyboard():
    markup = types.InlineKeyboardMarkup(row_width=1)
    markup.add(
        types.InlineKeyboardButton("📋 Текущие объекты", callback_data="list_current"),
        types.InlineKeyboardButton("✅ Завершенные объекты", callback_data="list_completed"),
        types.InlineKeyboardButton("➕ Добавить объект", callback_data="add_object_start"),
        types.InlineKeyboardButton("💾 Выгрузить отчёт", callback_data="export_report"),
    )
    return markup

def status_keyboard():
    markup = types.InlineKeyboardMarkup(row_width=2)
    buttons = []
    for key, label in STATUS_LABELS.items():
        buttons.append(
            types.InlineKeyboardButton(f"{STATUS_EMOJI[key]} {label}", callback_data=f"status_{key}")
        )
    markup.add(*buttons)
    return markup
