import os
import threading
import telebot
import yt_dlp
import google.generativeai as genai
from instagrapi import Client
from flask import Flask

# Environment Variables (Set these in Render Dashboard later)
TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")
IG_USERNAME = os.environ.get("IG_USERNAME")
IG_PASSWORD = os.environ.get("IG_PASSWORD")

# --- FLASK SERVER SETUP (For Render) ---
app = Flask(__name__)

@app.route('/')
def health_check():
    return "Bot is running beautifully!"

def run_web_server():
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port)

# Start Flask in a separate thread
threading.Thread(target=run_web_server, daemon=True).start()

# --- BOT SETUP ---
bot = telebot.TeleBot(TELEGRAM_BOT_TOKEN)
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')
ig = Clieimport os
import threading
import telebot
import yt_dlp
import google.generativeai as genai
from instagrapi import Client
from flask import Flask

# Environment Variables (Set these in Render Dashboard later)
TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")
IG_USERNAME = os.environ.get("IG_USERNAME")
IG_PASSWORD = os.environ.get("IG_PASSWORD")

# --- FLASK SERVER SETUP (For Render) ---
app = Flask(__name__)

@app.route('/')
def health_check():
    return "Bot is running beautifully!"

def run_web_server():
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port)

# Start Flask in a separate thread
threading.Thread(target=run_web_server, daemon=True).start()

# --- BOT SETUP ---
bot = telebot.TeleBot(TELEGRAM_BOT_TOKEN)
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')
ig = Client()

print("Logging into Instagram...")
try:
    ig.login(IG_USERNAME, IG_PASSWORD)
    print("Instagram login successful!")
except Exception as e:
    print(f"Failed to login: {e}")

@bot.message_handler(func=lambda message: 'x.com' in message.text or 'twitter.com' in message.text)
def process_x_link(message):
    url = message.text.strip()
    bot.reply_to(message, "🔗 Processing link...")
    video_filename = f"video_{message.chat.id}.mp4"
    
    ydl_opts = {'outtmpl': video_filename, 'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/mp4', 'quiet': True}

    try:
        bot.send_message(message.chat.id, "📥 Downloading...")
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            tweet_text = info.get('title', info.get('description', 'Cool video!'))

        bot.send_message(message.chat.id, "🧠 Generating caption...")
        prompt = f"Rewrite this viral X post into a highly engaging Instagram Reel caption with 5 hashtags. Return ONLY the caption text: '{tweet_text}'"
        caption = model.generate_content(prompt).text.strip()

        bot.send_message(message.chat.id, "🚀 Uploading Reel...")
        ig.clip_upload(video_filename, caption)
        bot.send_message(message.chat.id, "✅ Reel posted successfully!")

    except Exception as e:
        bot.send_message(message.chat.id, f"❌ Error: {str(e)}")
    finally:
        if os.path.exists(video_filename):
            os.remove(video_filename)

# Start Bot
bot.infinity_polling()nt()

print("Logging into Instagram...")
try:
    ig.login(IG_USERNAME, IG_PASSWORD)
    print("Instagram login successful!")
except Exception as e:
    print(f"Failed to login: {e}")

@bot.message_handler(func=lambda message: 'x.com' in message.text or 'twitter.com' in message.text)
def process_x_link(message):
    url = message.text.strip()
    bot.reply_to(message, "🔗 Processing link...")
    video_filename = f"video_{message.chat.id}.mp4"
    
    ydl_opts = {'outtmpl': video_filename, 'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/mp4', 'quiet': True}

    try:
        bot.send_message(message.chat.id, "📥 Downloading...")
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            tweet_text = info.get('title', info.get('description', 'Cool video!'))

        bot.send_message(message.chat.id, "🧠 Generating caption...")
        prompt = f"Rewrite this viral X post into a highly engaging Instagram Reel caption with 5 hashtags. Return ONLY the caption text: '{tweet_text}'"
        caption = model.generate_content(prompt).text.strip()

        bot.send_message(message.chat.id, "🚀 Uploading Reel...")
        ig.clip_upload(video_filename, caption)
        bot.send_message(message.chat.id, "✅ Reel posted successfully!")

    except Exception as e:
        bot.send_message(message.chat.id, f"❌ Error: {str(e)}")
    finally:
        if os.path.exists(video_filename):
            os.remove(video_filename)

# Start Bot
bot.infinity_polling()