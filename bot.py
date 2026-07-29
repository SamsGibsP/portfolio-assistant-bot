import telebot

# Ganti dengan Token Bot yang Anda dapatkan dari @BotFather
TOKEN = '8208054676:AAE31WnELTnuW2dcGOom3HpWh0SoYIF2bQE'

bot = telebot.TeleBot(TOKEN)

# Perintah /start
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Halo! Saya adalah bot asisten portofolio Samuel Gibson Phang. Ada yang bisa dibantu?")

# Merespons pesan teks biasa
@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, f"Pesan diterima: {message.text}")

print("Bot Telegram sedang berjalan...")
bot.infinity_polling()