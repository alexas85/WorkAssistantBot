from telebot import types
from data.storage import load_objects
from keyboards.keyboards import objects_submenu_keyboard
from config import STATUS_EMOJI, STATUS_LABELS


def register_objects_menu_handlers(bot):
    @bot.callback_query_handler(func=lambda call: call.data == "menu_objects")
    def show_objects_submenu(call):
        bot.answer_callback_query(call.id)
        bot.edit_message_text(
            "Меню объектов:",
            call.message.chat.id,
            call.message.message_id,
            reply_markup=objects_submenu_keyboard(),
        )

    @bot.callback_query_handler(func=lambda call: call.data == "list_current")
    def list_current_objects(call):
        bot.answer_callback_query(call.id)
        objects = load_objects()
        current = [o for o in objects if o["status"] != "done"]
        if not current:
            bot.send_message(call.message.chat.id, "Нет текущих объектов.")
            return
        markup = types.InlineKeyboardMarkup(row_width=1)
        for obj in current:
            emoji = STATUS_EMOJI.get(obj["status"], "❓")
            label = STATUS_LABELS.get(obj["status"], obj["status"])
            markup.add(types.InlineKeyboardButton(
                f"{emoji} №{obj['id']} — {obj['name']} ({label})",
                callback_data=f"object_{obj['id']}",
            ))
        bot.send_message(call.message.chat.id, "Текущие объекты:", reply_markup=markup)

    @bot.callback_query_handler(func=lambda call: call.data == "list_completed")
    def list_completed_objects(call):
        bot.answer_callback_query(call.id)
        objects = load_objects()
        completed = [o for o in objects if o["status"] == "done"]
        if not completed:
            bot.send_message(call.message.chat.id, "Нет завершённых объектов.")
            return
        markup = types.InlineKeyboardMarkup(row_width=1)
        for obj in completed:
            markup.add(types.InlineKeyboardButton(
                f"🎉 №{obj['id']} — {obj['name']}",
                callback_data=f"object_{obj['id']}",
            ))
        bot.send_message(call.message.chat.id, "Завершённые объекты:", reply_markup=markup)
