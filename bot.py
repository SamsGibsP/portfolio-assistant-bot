import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# Ganti dengan Token Bot dari @BotFather
TOKEN = '8208054676:AAE31WnELTnuW2dcGOom3HpWh0SoYIF2bQE'

bot = telebot.TeleBot(TOKEN)

# 1. Perintah /start & /menu (Menampilkan Tombol Interaktif)
@bot.message_handler(commands=['start', 'menu'])
def send_welcome(message):
    markup = InlineKeyboardMarkup()
    markup.row_width = 2
    
    # Tombol aksi
    btn_web = InlineKeyboardButton("🌐 Website Portofolio", url="https://samuelphang.vercel.app")
    btn_skills = InlineKeyboardButton("💡 Skills & Tech", callback_data="skills")
    btn_projects = InlineKeyboardButton("🚀 Proyek Utama", callback_data="projects")
    btn_contact = InlineKeyboardButton("📬 Kontak Samuel", callback_data="contact")
    
    markup.add(btn_web, btn_skills, btn_projects, btn_contact)
    
    teks = (
        "Halo! 👋 Saya adalah Bot Asisten Portofolio **Samuel Gibson Phang**.\n\n"
        "Silakan pilih menu di bawah ini untuk menjelajahi profil, keahlian, dan proyek saya:"
    )
    bot.reply_to(message, teks, parse_mode="Markdown", reply_markup=markup)

# 2. Perintah /cv atau /resume (Mengirim Dokumen CV)
@bot.message_handler(commands=['cv', 'resume'])
def send_cv(message):
    bot.send_chat_action(message.chat.id, 'upload_document')
    try:
        # Pastikan file PDF CV ada di folder yang sama dengan bot.py
        with open('CV_Samuel_Gibson_Phang.pdf', 'rb') as cv_file:
            bot.send_document(
                message.chat.id, 
                cv_file, 
                caption="📄 Berikut adalah CV terbaru Samuel Gibson Phang."
            )
    except FileNotFoundError:
        bot.reply_to(message, "Maaf, file CV sedang diperbarui. Silakan kunjungi website untuk info terbaru!")

# 3. Handler untuk Tombol Interaktif (Callback Query)
@bot.callback_query_handler(func=lambda call: True)
def handle_callback(call):
    if call.data == "skills":
        skills_text = (
            "🛠 **Technical Skills & Tools:**\n"
            "• **Data & ML:** Python, R, SQL, Statistical Modeling\n"
            "• **Operations Research:** Optimasi, Analisis Sistem\n"
            "• **Full-Stack & Tools:** Next.js, Tailwind CSS, LaTeX"
        )
        bot.send_message(call.message.chat.id, skills_text, parse_mode="Markdown")
        
    elif call.data == "projects":
        projects_text = (
            "📁 **Featured Projects:**\n"
            "1. **Data Analytics Portfolios** - Predictive modeling & statistical research.\n\n"
            "🔗 Cek selengkapnya di [Website Portofolio](https://samuelphang.vercel.app)"
        )
        bot.send_message(call.message.chat.id, projects_text, parse_mode="Markdown")
        
    elif call.data == "contact":
        contact_text = (
            "📬 **Hubungi Samuel:**\n"
            "• **Email:** samsgibsp@gmail.com\n"
            "• **LinkedIn:** linkedin.com/in/samuel-gibson-phang\n"
            "• **GitHub:** github.com/SamsGibsP"
        )
        bot.send_message(call.message.chat.id, contact_text, parse_mode="Markdown")

# 4. Handler Pesan Teks Bebas (Paling bawah sebelum polling agar tidak mencaplok command lain)
@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, f"Pesan diterima: {message.text}. Ketik /menu untuk melihat opsi interaktif.")

# 5. Jalankan Bot (WAJIB di baris paling akhir script!)
print("Bot Telegram sedang berjalan...")
bot.infinity_polling()