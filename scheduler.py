
import asyncio
import logging
from datetime import datetime, timedelta

from aiogram import Bot

from config import ownerID, reportHour, reportMinute, timeZone
from services.reports import create_daily_report

logger = logging.getLogger(__name__)


async def daily_report_loop(bot: Bot):
    """Send one report every day at the configured local time."""

    while True:
        now = datetime.now(timeZone)

        next_report = now.replace(
            hour=reportHour,
            minute=reportMinute,
            second=0,
            microsecond=0
        )

        if next_report <= now:
            next_report += timedelta(days=1)

        seconds_until_report = (
            next_report - now
        ).total_seconds()

        logger.info(
            "Next daily report: %s",
            next_report.isoformat()
        )

        await asyncio.sleep(seconds_until_report)

        try:
            report = create_daily_report()

            # Send the report in chunks if it is long.
            chunk_size = 4000

            for start in range(0, len(report), chunk_size):
                await bot.send_message(
                    chat_id=ownerID,
                    text=report[start:start + chunk_size]
                )

            logger.info("Daily report sent successfully")

        except Exception:
            logger.exception("Failed to send daily report")
