from collections import Counter
from datetime import datetime, timedelta

from config import groupID, timeZone
from storage import load_messages


def create_daily_report(report_date=None):
    """Create a report for a selected date. Defaults to yesterday."""
    print("works")

    if report_date is None:
        report_date = datetime.now(timeZone).date() - timedelta(days=1)

    messages = []

    for item in load_messages():
        try:
            message_time = datetime.fromisoformat(item["message_time"])

            if message_time.date() != report_date:
                continue

            if groupID != 0 and item["group_id"] != groupID:
                continue

            messages.append(item)

        except (KeyError, ValueError, TypeError):
            continue

    if not messages:
        return (
            "📊 GroupPulse Report\n"
            f"📅 Date: {report_date}\n\n"
            "No messages were recorded for this date."
        )

    sender_counts = Counter()
    sender_names = {}

    for item in messages:
        sender_id = item.get("sender_id")
        sender_name = item.get("sender_name") or "Unknown sender"

        sender_key = (
            str(sender_id)
            if sender_id is not None
            else f"anonymous:{item['group_id']}:{sender_name}"
        )

        sender_counts[sender_key] += 1
        sender_names[sender_key] = sender_name

    report_lines = [
        "📊 GroupPulse Report",
        f"📅 Date: {report_date}",
        "",
        f"💬 Total messages: {len(messages)}",
        f"👥 Active participants: {len(sender_counts)}",
        "",
        "🏆 Top 10 participants:",
    ]

    for rank, (sender_key, count) in enumerate(
        sender_counts.most_common(10), start=1
    ):
        report_lines.append(
            f"{rank}. {sender_names[sender_key]}: {count} messages"
        )

    report_lines.extend(["", "🕒 Latest messages:"])

    latest_messages = sorted(
        messages,
        key=lambda item: item["message_time"],
        reverse=True
    )[:10]

    for item in latest_messages:
        message_time = datetime.fromisoformat(item["message_time"])
        time_text = message_time.strftime("%H:%M")

        sender = item.get("sender_name") or "Unknown sender"
        message_text = item.get("text") or "[No text]"
        message_text = " ".join(message_text.split())

        if len(message_text) > 120:
            message_text = message_text[:117] + "..."

        report_lines.append(
            f"\n{time_text} | {sender}\n{message_text}"
        )

    return "\n".join(report_lines)
