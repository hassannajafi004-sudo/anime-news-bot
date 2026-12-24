import os
import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# توکن ربات (از BotFather)
BOT_TOKEN = os.environ.get("9167379120:AAE3Vmfn8iYemQ65R0hMyMxPmmGw0UEkdFI", "9167379120:AAE3Vmfn8iYemQ65R0hMyMxPmmGw0UEkdFI")
BOT_TOKEN = os.environ.get("9167379120:AAE3Vmfn8iYemQ65R0hMyMxPmmGw0UEkdFI", "")
CHANNEL_ID = os.environ.get("@AVANewsX", "")
CHANNEL_ID = os.environ.get("@AVANewsX", "")

def get_anime_news():
    """دریافت اخبار انیمه از Kitsu API"""
    try:
        url = "https://api.kitsu.io/feeds"
        headers = {"Accept": "application/vnd.api+json"}
        r = requests.get(url, headers=headers, timeout=10)
        data = r.json()
        news_list = []
        for item in data.get("data", [])[:5]:
            attrs = item.get("attributes", {})
            title = attrs.get("title", "بدون عنوان")
            title_en = attrs.get("subtype", "")
            news_list.append(f"🎬 {title}")
        return "\n".join(news_list) if news_list else "📭 خبر جدیدی نیست"
    except Exception as e:
        return f"⚠️ خطا در دریافت اخبار: {e}"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 سلام! من ربات خبر انیمه‌ام.\n"
        "📰 /news برای آخرین اخبار انیمه"
    )

async def news(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = await update.message.reply_text("⏳ در حال دریافت اخبار...")
    news_text = get_anime_news()
    await msg.edit_text(f"📢 <b>اخبار انیمه</b>\n\n{news_text}", parse_mode="HTML")

async def broadcast(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """ارسال خبر به کانال"""
    news_text = get_anime_news()
    await context.bot.send_message(
        chat_id=CHANNEL_ID,
        text=f"📢 <b>اخبار انیمه</b>\n\n{news_text}",
        parse_mode="HTML"
    )
    await update.message.reply_text("✅ خبر به کانال ارسال شد!")

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("news", news))
    app.add_handler(CommandHandler("broadcast", broadcast))
    print("🤖 ربات روشن شد...")
    app.run_polling()

if __name__ == "__main__":
    main()
