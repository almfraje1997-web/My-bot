import telebot

TOKEN = '8847195271:AAEWHFCqLOxlozFE6i8Ou8beJ8g_ik8PKbw'

bot = telebot.TeleBot(TOKEN)

# أمر /start عند تشغيل البوت
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "أهلاً بك! البوت يعمل الآن بنجاح 🚀")

# أمر /help للمساعدة
@bot.message_handler(commands=['help'])
def send_help(message):
    bot.reply_to(message, "أرسل لي أي رسالة وسأقوم بالرد عليك!")

# الرد التلقائي على باقي الرسائل
@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, f"وصلتني رسالتك: {message.text}")

# تشغيل البوت باستمرار
print("Bot is running...")
bot.infinity_polling()
