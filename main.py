import os
from dotenv import load_dotenv
import calc, get_price
import handlers
import telebot
from telebot import types
load_dotenv()

bot = telebot.TeleBot(os.environ.get("TOKEN"), parse_mode=None) 

@bot.message_handler(commands=['info'])
def send_info(message):
    bot.send_message(message.chat.id, "Ви зможете дізнатись більше з нашого документу. Ось посилання на гітхаб репозиторій проекту: \n https://github.com/dedzen/telegram-crypto-advice")
@bot.message_handler(commands=['start'])
def send_welcome_inline(message):
    markup = types.InlineKeyboardMarkup()
    btn_1 = types.InlineKeyboardButton('Історія', callback_data='history')
    btn_2 = types.InlineKeyboardButton('Майбутнє', callback_data='future')
    btn_3 = types.InlineKeyboardButton('Хайп', callback_data='hype')
    btn_4 = types.InlineKeyboardButton('Що зараз?', callback_data='current')
    btn_5 = types.InlineKeyboardButton('Світ', callback_data='countries')
    btn_6 = types.InlineKeyboardButton('Важливі люди', callback_data='gallery')
    btn_7 = types.InlineKeyboardButton('Скільки я можу заробити?', callback_data='mining')
    markup.add(btn_1, btn_2, btn_3, btn_4, btn_5, btn_6, btn_7)

    bot.send_message(message.chat.id, "Оберіть про що хочете дізнатись😊", reply_markup=markup)
@bot.message_handler(commands=['price'])
def send_price(message):
    pass

@bot.callback_query_handler(func=lambda call: True)
def main_handler(call):
    match call.data:
        case "exit_text" | "exit_image" | "exit_calc":
            handlers.exit_handler(call, bot)
        case "left" | "right":
            handlers.scroll_handler(call, bot)
        case "mining":
            msg = bot.send_message(call.message.chat.id, "Бажаєте дізнатись скільки заробите за Х годин майнінгу на середньому майнері Antminer S19 Pro?\n\nВведіть кількість годин, та я порахую скільки ви заробите з київськими цінами на світло.\n\nКількість годин:")
            bot.register_next_step_handler(msg, calc_handler)
        case _:
            handlers.main_handler(call, bot)

def calc_handler(msg):
    markup = types.InlineKeyboardMarkup()
    btn_1 = types.InlineKeyboardButton("Повернутись назад", callback_data="exit_calc")
    markup.add(btn_1)
    try:
        h = int(msg.text)
    except:
        bot.send_message(msg.chat.id, "Invalid data", reply_markup=markup)
        return
    bot.send_message(msg.chat.id, calc.calc(h), reply_markup=markup)

bot.infinity_polling()

