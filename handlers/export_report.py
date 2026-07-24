from data.storage import load_objects
from data.report import generate_report_text, write_report
from config import REPORT_FILE


def register_export_report_handler(bot):
    @bot.callback_query_handler(func=lambda call: call.data == "export_report")
    def export_report(call):
        bot.answer_callback_query(call.id)
        objects = load_objects()
        if not objects:
            bot.send_message(call.message.chat.id, "Нет объектов для отчёта.")
            return
        text = generate_report_text(objects)
        write_report(text)
        with open(REPORT_FILE, "rb") as f:
            bot.send_document(call.message.chat.id, f, caption="Отчёт по объектам")
