from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton
import yt_dlp
import os

API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")
BOT_TOKEN = os.getenv("BOT_TOKEN")

app = Client("ZafulSongz", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

# --- Helper function to get audio ---
def get_audio_url(query):
    with yt_dlp.YoutubeDL({'format': 'bestaudio', 'quiet': True}) as ydl:
        info = ydl.extract_info(f"ytsearch:{query}", download=False)['entries'][0]
        return info['url'], info['title']

# --- /start Command ---
@app.on_message(filters.command("start"))
async def start(_, msg):
    await msg.reply_text(
        "🎧 Welcome to ZafulSongz!\n\n"
        "Type /help to see what DJ Zaful can do for you 😎",
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("💬 Support", url="https://t.me/yourchannelname")]
        ])
    )

# --- /play Command ---
@app.on_message(filters.command("play"))
async def play(_, msg):
    if len(msg.command) < 2:
        return await msg.reply("😅 Bhai gaane ka naam toh likh!")
    query = " ".join(msg.command[1:])
    await msg.reply("🔍 Searching for the song...")
    try:
        url, title = get_audio_url(query)
        buttons = InlineKeyboardMarkup([
            [
                InlineKeyboardButton("⏸ Pause", callback_data="pause"),
                InlineKeyboardButton("▶️ Resume", callback_data="resume")
            ],
            [
                InlineKeyboardButton("⏮ Replay", callback_data=f"replay|{query}"),
                InlineKeyboardButton("⏭ Skip", callback_data="skip")
            ]
        ])
        await msg.reply_audio(url, caption=f"🎶 Now Playing: {title}", reply_markup=buttons)
    except Exception as e:
        await msg.reply(f"😢 Error: {e}")

# --- /pause Command ---
@app.on_message(filters.command("pause"))
async def pause(_, msg):
    await msg.reply("⏸ DJ ne gaana rok diya! (Bas code level pause hai, real stream nahi 😅)")

# --- /resume Command ---
@app.on_message(filters.command("resume"))
async def resume(_, msg):
    await msg.reply("▶️ Chalo phir se nachao sabko, DJ back in action 🔥")

# --- /stop Command ---
@app.on_message(filters.command("stop"))
async def stop(_, msg):
    await msg.reply("🛑 DJ ko chhutti de di gayi! (Bot stopped logically 😅)")

# --- /help Command ---
@app.on_message(filters.command("help"))
async def help(_, msg):
    await msg.reply_text(
        "🎧 ZafulSongz Command List:\n\n"
        "🎵 /play <song> – Gaana bajane ke liye\n"
        "🛑 /stop – DJ ko chhutti dene ke liye\n"
        "⏸ /pause – Gaana rokne ke liye\n"
        "▶️ /resume – Phir se nachane ke liye\n"
        "📚 /help – Gyaan lene ke liye\n\n"
        "Enjoy your beats with ZafulSongz 💫"
    )

# --- Button Actions ---
@app.on_callback_query()
async def cb_handler(_, query):
    data = query.data
    if data.startswith("replay"):
        song = data.split("|", 1)[1]
        await query.message.reply(f"🔁 Replaying {song} ...")
        url, title = get_audio_url(song)
        await query.message.reply_audio(url, caption=f"🎶 Replaying: {title}")
    elif data == "skip":
        await query.message.reply("⏭ Song skipped!")
    elif data == "pause":
        await query.message.reply("⏸ DJ ne thoda rest liya!")
    elif data == "resume":
        await query.message.reply("▶️ DJ wapas aa gaya! Nacho sab log 💃🕺")

app.run()