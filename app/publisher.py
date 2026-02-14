import feedparser
from aiogram import Bot
from app.storage import Storage
from app.config import CHAT_ID, THREAD_ID


class NewsPublisher:
    def __init__(self, bot: Bot):
        self.bot = bot
        self.storage = Storage()

    async def check_and_publish(self, feeds: list[str]):
        for feed_url in feeds:
            feed = feedparser.parse(feed_url)

            for entry in feed.entries[:5]:
                link = entry.get("link")
                title = entry.get("title")

                if not link or self.storage.exists(link):
                    continue

                message = f"📰 <b>{title}</b>\n\n🔗 {link}"

                await self.bot.send_message(
                    chat_id=CHAT_ID,
                    message_thread_id=THREAD_ID,
                    text=message,
                    parse_mode="HTML",
                    disable_web_page_preview=False
                )

                self.storage.add(link)
    