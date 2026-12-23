from datetime import datetime
from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from config import ownerID, timeZone
from storage import load_messages
from services.reports import create_daily_report

router = Router()


def is_owner(message: Message) -> bool:
    return (
        message.chat.type == "private"
        and message.from_user is not None
        and message.from_user.id == ownerID
    )


@router.message(Command("start"))
async def start_command(message: Message):
    print("START command received")

    if not is_owner(message):
        await message.answer("Access denied.")
        return

    await message.answer(
        "Welcome to GroupPulse!\n\n"
        "Available commands:\n"
        "/start - Show this menu\n"
        "/status - View collection statistics\n"
        "/report - Generate yesterday's report"
    )


@router.message(Command("status"))
async def status_command(message: Message):
    print("STATUS command received")

    if not is_owner(message):
        await message.answer("Access denied.")
        return

    messages = load_messages()

    group_ids = {
        item.get("group_id")
        for item in messages
        if item.get("group_id") is not None
    }

    await message.answer(
        "📊 GroupPulse Status\n\n"
        f"💬 Saved messages: {len(messages)}\n"
        f"👥 Groups recorded: {len(group_ids)}"
    )

@router.message(Command("report"))
async def report_command(message: Message):
    if not is_owner(message):
        await message.answer("Access denied.")
        return

    report = create_daily_report()

    for start in range(0, len(report), 4000):
        await message.answer(report[start:start + 4000])


@router.message(Command("today"))
async def today_command(message: Message):
    if not is_owner(message):
        await message.answer("Access denied.")
        return

    today = datetime.now(timeZone).date()
    report = create_daily_report(report_date=today)

    for start in range(0, len(report), 4000):
        await message.answer(report[start:start + 4000])
