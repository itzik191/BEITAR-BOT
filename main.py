import os
import requests
import threading
from flask import Flask
from telegram.ext import ApplicationBuilder, MessageHandler, filters

# הגדרות הבוט
TOKEN = "8322828274:AAHF0hWjXt55tiQfDta_SfqAaJTQUo3TGDQ"
HF_API_TOKEN = "כאן_תכניס_את_הטוקן_שלך_מ-HuggingFace"
API_URL = "https://api-inference.huggingface.co/models/runwayml/stable-diffusion-v1-5"
headers = {"Authorization": f"Bearer {HF_API_TOKEN}"}

# שרת Flask שחיוני לעבודה ב-Render
app = Flask(name)
@app.route('/')
def home():
    return "הבוט פעיל!"

def run_flask():
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)

# פונקציית יצירת תמונה
async def create_image(update, context):
    await update.message.reply_text("⏳ מייצר תמונה...")
    try:
        response = requests.post(API_URL, headers=headers, json={"inputs": update.message.text}, timeout=90)
        if response.status_code == 200:
            await update.message.reply_photo(photo=response.content)
        else:
            await update.message.reply_text("❌ שגיאה בשרת, נסה שוב.")
    except:
        await update.message.reply_text("❌ תקלה טכנית.")

if name == 'main':
    # מריץ את שרת ה-Flask ברקע
    threading.Thread(target=run_flask).start()
    
    # מפעיל את הבוט
    bot_app = ApplicationBuilder().token(TOKEN).build()
    bot_app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), create_image))
    bot_app.run_polling()