from datetime import datetime
from config import STATUS_EMOJI, STATUS_LABELS, REPORT_FILE

def generate_report_text(objects):
    lines = []
    lines.append("ОТЧЁТ ПО ОБЪЕКТАМ МОНТАЖА МУСОРОПРОВОДОВ")
    lines.append(datetime.now().strftime("%Y-%m-%d %H:%M"))
    lines.append("")
    for obj in objects:
        emoji = STATUS_EMOJI.get(obj["status"], "❓")
        label = STATUS_LABELS.get(obj["status"], obj["status"])
        lines.append(f"№{obj['id']} — {obj['name']}")
        lines.append(f"Адрес: {obj['address']}")
        lines.append(f"Статус: {emoji} {label}")
        lines.append(f"Контакты: {obj.get('contacts', '—')}")
        notes = obj.get("notes", "").strip()
        if notes:
            lines.append(f"Примечания: {notes}")
        lines.append("-" * 40)
    return "\n".join(lines)

def write_report(text):
    with open(REPORT_FILE, "w", encoding="utf-8") as f:
        f.write(text)
