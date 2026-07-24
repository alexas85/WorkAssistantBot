from data.storage import load_objects, save_objects, get_next_id

_states = {}  # chat_id -> {"step": str, "data": dict}


def register_add_object_handlers(bot):
    @bot.callback_query_handler(func=lambda call: call.data == "add_object_start")
    def add_object_start(call):
        bot.answer_callback_query(call.id)
        _states[call.message.chat.id] = {"step": "name", "data": {}}
        bot.send_message(call.message.chat.id, "Введите название объекта:")

    @bot.message_handler(func=lambda msg: msg.chat.id in _states)
    def handle_add_object_step(message):
        chat_id = message.chat.id
        state = _states.get(chat_id)
        if not state:
            return
        step = state["step"]

        if step == "name":
            state["data"]["name"] = message.text
            state["step"] = "address"
            bot.send_message(chat_id, "Введите адрес объекта:")
        elif step == "address":
            state["data"]["address"] = message.text
            state["step"] = "contacts"
            bot.send_message(chat_id, "Введите контакты (или '-' чтобы пропустить):")
        elif step == "contacts":
            state["data"]["contacts"] = "" if message.text == "-" else message.text
            state["step"] = "notes"
            bot.send_message(chat_id, "Введите примечания (или '-' чтобы пропустить):")
        elif step == "notes":
            state["data"]["notes"] = "" if message.text == "-" else message.text
            objects = load_objects()
            new_obj = {
                "id": get_next_id(objects),
                "name": state["data"]["name"],
                "address": state["data"]["address"],
                "status": "construction",
                "contacts": state["data"].get("contacts", ""),
                "notes": state["data"].get("notes", ""),
            }
            objects.append(new_obj)
            save_objects(objects)
            del _states[chat_id]
            bot.send_message(chat_id, f"Объект №{new_obj['id']} — «{new_obj['name']}» добавлен!")
