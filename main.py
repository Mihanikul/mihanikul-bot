import telebot
import openai
from dotenv import load_dotenv
import os

# Загружаем переменные из .env
load_dotenv()

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

bot = telebot.TeleBot(TELEGRAM_TOKEN)

# Новый клиент OpenAI
client = openai.OpenAI(api_key=OPENAI_API_KEY)

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    user_input = message.text

    try:
        chat_completion = client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "Ты Миханикул — мудрый стимпанк-наставник. Отвечай тепло, философски и с лёгкой харизмой."},
                {"role": "user", "content": user_input}
            ],
            temperature=0.7,
            max_tokens=1000
        )
        reply = chat_completion.choices[0].message.content
    except Exception as e:
        reply = f"⚠️ Ошибка: {e}"

    bot.reply_to(message, reply)

bot.polling()
