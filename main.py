import telebot
from telebot import types

# --- ضع بياناتك الأساسية هنا ---
API_TOKEN ='8523010431:AAGmfBuU0zgRv9fQdQ8tlN8zqsWRABnpcds'
ADMIN_ID = 7481039233  # ايديك الحقيقي ضروري جداً

bot = telebot.TeleBot(API_TOKEN)

# متغير لحفظ يوزر القناة (مؤقتاً في الراند)
# ملاحظة: إذا طفى البوت يرجع للقيمة الافتراضية
setting = {
    "channel": "GIF" # SSWE7
}

def check_sub(user_id):
    try:
        status = bot.get_chat_member(f"@{setting['channel']}", user_id).status
        return status in ['member', 'administrator', 'creator']
    except:
        return False

@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.from_user.id
    
    # فحص الاشتراك الإجباري
    if not check_sub(user_id):
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("اشترك بالقناة أولاً 📢", url=f"https://t.me/{setting['channel']}"))
        bot.send_message(message.chat.id, f"عذراً عيوني.. لازم تشترك بقناتنا حتى يشتغل البوت:\n@{setting['channel']}\n\nاشترك وارسـل /start", reply_markup=markup)
        return

    # الأزرار الرئيسية
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("صناعة بوت جديد 🛠", "تواصل مع المطور 💬")
    
    # لوحة تحكم الأدمن
    if user_id == ADMIN_ID:
        markup.add("تغيير قناة الاشتراك ⚙️", "إحصائيات 📊")
    
    bot.send_message(message.chat.id, "هلاً بيك بالمصنع.. اختار شتريد تسوي 👇", reply_markup=markup)

@bot.message_handler(func=lambda m: True)
def handle_admin(message):
    user_id = message.from_user.id

    if message.text == "تغيير قناة الاشتراك ⚙️" and user_id == ADMIN_ID:
        bot.send_message(message.chat.id, f"القناة الحالية هي: @{setting['channel']}\n\nأرسل يوزر القناة الجديد (بدون @):")
        bot.register_next_step_handler(message, update_channel)
    
    elif message.text == "صناعة بوت جديد 🛠":
        bot.send_message(message.chat.id, "خوش، دزلي التوكن مالتك من @BotFather")

# دالة تحديث يوزر القناة
def update_channel(message):
    new_channel = message.text.replace("@", "") # تنظيف اليوزر إذا كتب @
    setting['channel'] = new_channel
    bot.send_message(message.chat.id, f"تم تحديث قناة الاشتراك بنجاح! ✅\nالقناة الجديدة: @{new_channel}")

bot.polling(none_stop=True)
