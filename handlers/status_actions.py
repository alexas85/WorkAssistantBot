from telebot import types
from data.storage import load_objects, save_objects
from config import STATUS_EMOJI, STATUS_LABELS


def register_status_actions_handlers(bot):
    @bot.callback_query_handler(func=lambda call: call.data.startswith("object_"))
    def show_object_detail(call):
        bot.answer_callback_query(call.id)
        obj_id = int(call.data.split("_", 1)[1])
        objects = load_objects()
        obj = next((o for o in objects if o["id"] == obj_id), None)
        if not obj:
            bot.send_message(call.message.chat.id, "Объект не найден.")
            return
        emoji = STATUS_EMOJI.get(obj["status"], "❓")
        label = STATUS_LABELS.get(obj["status"], obj["status"])
        text = (
            f"№{obj['id']} — {obj['name']}\n"
            f"Адрес: {obj['address']}\n"
            f"Статус: {emoji} {label}\n"
            f"Контакты: {obj.get('contacts', '—') or '—'}"
        )
        notes = obj.get("notes", "").strip()
        if notes:
            text += f"\nПримечания: {notes}"
        text += "\n\nВыберите новый статус:"
        markup = types.InlineKeyboardMarkup(row_width=2)
        for key, label_val in STATUS_LABELS.items():
            markup.add(types.InlineKeyboardButton(
                f"{STATUS_EMOJI[key]} {label_val}",
                callback_data=f"setstatus_{obj_id}_{key}",
            ))
        bot.send_message(call.message.chat.id, text, reply_markup=markup)

    @bot.callback_query_handler(func=lambda call: call.data.startswith("setstatus_"))
    def set_object_status(call):
        bot.answer_callback_query(call.id)
        # format: setstatus_{id}_{status_key} — split only twice to handle keys with underscores
        parts = call.data.split("_", 2)
        obj_id = int(parts[1])
        new_status = parts[2]
        objects = load_objects()
        obj = next((o for o in objects if o["id"] == obj_id), None)
        if not obj:
            bot.send_message(call.message.chat.id, "Объект не найден.")
            return
        obj["status"] = new_status
        save_objects(objects)
        emoji = STATUS_EMOJI.get(new_status, "❓")
        label = STATUS_LABELS.get(new_status, new_status)
        bot.send_message(
            call.message.chat.id,
            f"Статус объекта №{obj_id} обновлён: {emoji} {label}",
        )
