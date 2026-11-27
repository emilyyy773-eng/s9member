import os
import random
import logging
from datetime import datetime, time
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, MessageHandler,
    CallbackQueryHandler, ChatMemberHandler, ContextTypes, filters
)

# ── CONFIG ──────────────────────────────────────────────────────────────────
BOT_TOKEN = os.environ.get("BOT_TOKEN", "8842354955:AAHoKt9NXY3sbkFJ9icV9ErPLhxEu8x3wl4")
REGISTER_URL = "https://s9my.com/my-en/register?affiliate=0575000001"
RTP_BOT_USERNAME = "@S9AsiaGameTips_Bot"
LUCKY_GAME_URL = "https://PLACEHOLDER.com/lucky-game"  # Ganti bila web siap

# ── GAME LIST ────────────────────────────────────────────────────────────────
GAMES = [
    # Pragmatic Play
    {"name": "Gates of Olympus 1000", "provider": "Pragmatic Play"},
    {"name": "Sugar Rush 1000",        "provider": "Pragmatic Play"},
    {"name": "Starlight Princess 1000","provider": "Pragmatic Play"},
    {"name": "Sweet Bonanza 1000",     "provider": "Pragmatic Play"},
    {"name": "Big Bass Blast",         "provider": "Pragmatic Play"},
    {"name": "Mahjong Wins Triple Pot","provider": "Pragmatic Play"},
    {"name": "Gates of Olympus 2500",  "provider": "Pragmatic Play"},
    {"name": "5 Lions Megaways",       "provider": "Pragmatic Play"},
    {"name": "Great Ghosts!",          "provider": "Pragmatic Play"},
    {"name": "Big Bass Bonanza 1000",  "provider": "Pragmatic Play"},
    # Mega888
    {"name": "Fortune Tiger",          "provider": "Mega888"},
    {"name": "Lucky Neko",             "provider": "Mega888"},
    {"name": "Dragon Strike",          "provider": "Mega888"},
    {"name": "Caishen's Gold",         "provider": "Mega888"},
    {"name": "Great 88",               "provider": "Mega888"},
    {"name": "Wolf Hunters",           "provider": "Mega888"},
    {"name": "Golden Beauty",          "provider": "Mega888"},
    {"name": "God of Wealth",          "provider": "Mega888"},
    {"name": "Great Blue",             "provider": "Mega888"},
    {"name": "Mahjong Wins Gong Xi Fa Cai", "provider": "Mega888"},
]

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ── HELPERS ──────────────────────────────────────────────────────────────────
def get_today_game():
    """Same game all day — changes at midnight."""
    seed = int(datetime.now().strftime("%Y%m%d"))
    rng = random.Random(seed)
    return rng.choice(GAMES)

def main_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("📝 Daftar Sekarang", url=REGISTER_URL)],
        [InlineKeyboardButton("📊 Semak RTP Permainan", url=f"https://t.me/{RTP_BOT_USERNAME.lstrip('@')}")],
        [InlineKeyboardButton("🥚 Lucky Game Hari Ini", callback_data="lucky_game")],
    ])

# ── HANDLERS ─────────────────────────────────────────────────────────────────
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Triggered by /start in private chat."""
    await update.message.reply_text(
        "👋 *Selamat datang ke S9 Community!*\n\n"
        "Di sini kamu boleh:\n"
        "• 📊 Semak RTP permainan terkini\n"
        "• 🥚 Discover Lucky Game hari ini\n"
        "• 🎁 Nikmati info eksklusif ahli\n\n"
        "Pilih apa yang kamu nak buat:",
        parse_mode="Markdown",
        reply_markup=main_keyboard()
    )

async def welcome_new_member(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Triggered when someone joins the group."""
    for member in update.message.new_chat_members:
        if member.is_bot:
            continue
        name = member.first_name or "Ahli Baru"
        await update.message.reply_text(
            f"🎉 *Selamat datang, {name}!*\n\n"
            f"Kamu kini sebahagian daripada komuniti S9 — tempat kita share tips, "
            f"info RTP, dan lucky game setiap hari! 🔥\n\n"
            f"Jangan lupa:\n"
            f"• Ketik /menu untuk lihat semua pilihan\n"
            f"• Gunakan {RTP_BOT_USERNAME} untuk semak RTP permainan\n"
            f"• Ketik /lucky untuk tahu permainan tuah hari ini 🥚\n\n"
            f"Belum ada akaun? Daftar sekarang dan mula bermain! 👇",
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("📝 Daftar Sekarang", url=REGISTER_URL)],
                [InlineKeyboardButton("🥚 Lucky Game Hari Ini", callback_data="lucky_game")],
            ])
        )

async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """/menu command — works in group and private."""
    await update.message.reply_text(
        "🎮 *S9 Community — Menu Utama*\n\nPilih apa yang kamu nak:",
        parse_mode="Markdown",
        reply_markup=main_keyboard()
    )

async def lucky_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """/lucky command."""
    game = get_today_game()
    await update.message.reply_text(
        f"🥚 *Lucky Game Hari Ini*\n\n"
        f"Ketuk... ketuk... 💥\n\n"
        f"🎰 *{game['name']}*\n"
        f"Provider: {game['provider']}\n\n"
        f"Cuba nasib kamu sekarang! 🍀",
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("🎮 Main Sekarang", url=LUCKY_GAME_URL)],
            [InlineKeyboardButton("📝 Belum ada akaun? Daftar!", url=REGISTER_URL)],
        ])
    )

async def lucky_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Inline button callback for lucky game."""
    query = update.callback_query
    await query.answer()
    game = get_today_game()
    await query.message.reply_text(
        f"🥚 *Lucky Game Hari Ini*\n\n"
        f"Ketuk... ketuk... 💥\n\n"
        f"🎰 *{game['name']}*\n"
        f"Provider: {game['provider']}\n\n"
        f"Cuba nasib kamu sekarang! 🍀",
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("🎮 Main Sekarang", url=LUCKY_GAME_URL)],
            [InlineKeyboardButton("📝 Belum ada akaun? Daftar!", url=REGISTER_URL)],
        ])
    )

async def rtp_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """/rtp command."""
    await update.message.reply_text(
        f"📊 *Semak RTP Permainan*\n\n"
        f"Gunakan bot RTP rasmi S9 untuk semak peratusan kemenangan terkini:\n\n"
        f"👉 {RTP_BOT_USERNAME}\n\n"
        f"Taip nama permainan dan bot akan berikan maklumat RTP terkini untuk kamu!",
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("📊 Buka RTP Bot", url=f"https://t.me/{RTP_BOT_USERNAME.lstrip('@')}")],
        ])
    )

# ── DAILY BROADCAST (optional) ───────────────────────────────────────────────
async def daily_lucky_broadcast(context: ContextTypes.DEFAULT_TYPE):
    """
    Send daily lucky game to group.
    Set CHAT_ID env var to your group's chat ID.
    """
    chat_id = os.environ.get("GROUP_CHAT_ID")
    if not chat_id:
        return
    game = get_today_game()
    await context.bot.send_message(
        chat_id=chat_id,
        text=(
            f"🌅 *Selamat Pagi, Ahli S9!*\n\n"
            f"🥚 *Lucky Game Hari Ini*\n\n"
            f"🎰 *{game['name']}*\n"
            f"Provider: {game['provider']}\n\n"
            f"Ramai yang dah cuba pagi tadi — jangan ketinggalan! 🔥\n"
            f"Cuba sekarang dan share result kamu di sini 👇"
        ),
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("🎮 Main Sekarang", url=LUCKY_GAME_URL)],
            [InlineKeyboardButton("📝 Belum ada akaun? Daftar!", url=REGISTER_URL)],
        ])
    )

# ── MAIN ─────────────────────────────────────────────────────────────────────
def main():
    app = Application.builder().token(BOT_TOKEN).build()

    # Commands
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("menu",  menu))
    app.add_handler(CommandHandler("lucky", lucky_command))
    app.add_handler(CommandHandler("rtp",   rtp_command))

    # New member welcome
    app.add_handler(MessageHandler(filters.StatusUpdate.NEW_CHAT_MEMBERS, welcome_new_member))

    # Inline button callbacks
    app.add_handler(CallbackQueryHandler(lucky_callback, pattern="^lucky_game$"))

    # Daily broadcast at 9:00 AM MYT (UTC+8 = 01:00 UTC)
    app.job_queue.run_daily(
        daily_lucky_broadcast,
        time=time(hour=1, minute=0)  # 09:00 MYT
    )

    logger.info("S9 Bot started...")
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
