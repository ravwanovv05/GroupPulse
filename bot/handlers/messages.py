import logging
from aiogram import Router, F
from aiogram.types import Message

from config import groupID, timeZone
from storage import save_message

router = Router()
logger = logging.getLogger(__name__)


@router.message(F.chat.type.in_({"group", "supergroup"}))
async def collect_group_message(message: Message):
    """Collect messages from groups the bot is allowed to access."""

    if groupID != 0 and message.chat.id != groupID:
        return

    try:
        sender = message.from_user

        if sender:
            sender_id = sender.id
            sender_name = (
                sender.full_name
                or sender.username
                or str(sender.id)
            )
            username = sender.username
        else:
            # Handles messages sent on behalf of a group or channel.
            sender_id = None
            sender_name = (
                message.sender_chat.title
                if message.sender_chat
                else "Anonymous sender"
            )
            username = None

        message_text = message.text or message.caption or ""

        if message.text:
            message_type = "text"
        elif message.photo:
            message_type = "photo"
        elif message.video:
            message_type = "video"
        elif message.document:
            message_type = "document"
        elif message.voice:
            message_type = "voice"
        elif message.audio:
            message_type = "audio"
        elif message.sticker:
            message_type = "sticker"
        elif message.animation:
            message_type = "animation"
        elif message.video_note:
            message_type = "video_note"
        elif message.contact:
            message_type = "contact"
        elif message.location:
            message_type = "location"
        elif message.poll:
            message_type = "poll"
        elif message.new_chat_members:
            message_type = "new_members"
        elif message.left_chat_member:
            message_type = "member_left"
        else:
            message_type = "other"

        message_data = {
            "group_id": message.chat.id,
            "group_name": message.chat.title or "Unknown group",
            "message_id": message.message_id,
            "sender_id": sender_id,
            "sender_name": sender_name,
            "username": username,
            "message_type": message_type,
            "text": message_text,
            "message_time": message.date.astimezone(
                timeZone
            ).isoformat(),
        }

        save_message(message_data)

    except Exception:
        logger.exception("Could not save group message")
