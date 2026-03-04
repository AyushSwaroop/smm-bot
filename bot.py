import telebot
import requests
from telebot.types import ReplyKeyboardMarkup, KeyboardButton

TOKEN = "8405272894:AAGCnDTy1GSAzYT9PuD7qcCbya2p3fK7YFk"
API_KEY = "6642b831b5cc49b62b2a13fcc283fae8"
API_URL = "https://weesmm.com/api/v2"

bot = telebot.TeleBot(TOKEN)

user_step = {}

def menu():
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row("📈 SMM Services","📺 OTT Accounts")
    markup.row("🎮 BGMI POP","💳 Payment")
    markup.row("🧑‍💻 Admin Contact")
    return markup


@bot.message_handler(commands=['start'])
def start(msg):
    bot.send_message(
        msg.chat.id,
        "🔥 WELCOME TO THE ULTIMATE DIGITAL STORE BY AYUSH 🔥\n\nChoose service:",
        reply_markup=menu()
    )


@bot.message_handler(func=lambda m: m.text=="🧑‍💻 Admin Contact")
def admin(m):
    bot.send_message(m.chat.id,"Contact admin:\nhttps://t.me/theogayush")


@bot.message_handler(func=lambda m: m.text=="💳 Payment")
def payment(m):
    upi="upi://pay?pa=theogayush@okaxis&pn=Ayush&am=100"
    bot.send_message(m.chat.id,f"Pay using UPI\n\n{upi}")


@bot.message_handler(func=lambda m: m.text=="🎮 BGMI POP")
def bgmi(m):
    user_step[m.chat.id]="bgmi_qty"
    bot.send_message(m.chat.id,"Send quantity\nRate ₹3 per 1K\nExample: 10K or 10000")


@bot.message_handler(func=lambda m: m.text=="📈 SMM Services")
def smm(m):

    data={
        "key":API_KEY,
        "action":"services"
    }

    r=requests.post(API_URL,data=data).json()

    text="Available Services\n\n"
    for i,s in enumerate(r[:20]):
        text+=f"{i+1}. {s['name']} | ₹{float(s['rate'])+6}\n"

    bot.send_message(m.chat.id,text+"\nSend service number")
    user_step[m.chat.id]="service"


@bot.message_handler(func=lambda m: True)
def handler(m):

    step=user_step.get(m.chat.id)

    if step=="service":
        user_step[m.chat.id]="link"
        user_step[str(m.chat.id)+"service"]=m.text
        bot.send_message(m.chat.id,"Send link")

    elif step=="link":
        user_step[m.chat.id]="qty"
        user_step[str(m.chat.id)+"link"]=m.text
        bot.send_message(m.chat.id,"Send quantity")

    elif step=="qty":

        service=user_step[str(m.chat.id)+"service"]
        link=user_step[str(m.chat.id)+"link"]
        qty=m.text

        data={
            "key":API_KEY,
            "action":"add",
            "service":service,
            "link":link,
            "quantity":qty
        }

        r=requests.post(API_URL,data=data).json()

        bot.send_message(
            m.chat.id,
            f"✅ Order placed!\n\nOrder ID: {r}"
        )

        user_step[m.chat.id]=None


bot.infinity_polling()