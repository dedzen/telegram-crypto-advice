import telebot
from telebot import types
import get_price

#Will be changed with actual text and images
gallery_keys = {"1": 0, "2":1, "3":2, "4":3, "5":4, "6":5, "7":6, "8":7}
gallery_text = {0: "Person 1", 1: "Person 2", 2: "Person 3", 3: "Person 4", 4: "Person 5", 5: "Person 6", 6: "Person 7", 7: "Person 8"}
gallery_images = {0:"emoti.jpg", 1:"emoti.jpg", 2:"emoti.jpg", 3:"emoti.jpg", 4:"emoti.jpg", 5:"emoti.jpg", 6:"emoti.jpg", 7:"emoti.jpg"}

def exit_handler(call, bot):
    if call.data == "exit_text":
        markup = types.InlineKeyboardMarkup()
        # Add buttons with callback data
        btn_1 = types.InlineKeyboardButton('Історія', callback_data='history')
        btn_2 = types.InlineKeyboardButton('Майбутнє', callback_data='future')
        btn_3 = types.InlineKeyboardButton('Хайп', callback_data='hype')
        btn_4 = types.InlineKeyboardButton('Що зараз?', callback_data='current')
        btn_5 = types.InlineKeyboardButton('Світ', callback_data='countries')
        btn_6 = types.InlineKeyboardButton('Важливі люди', callback_data='gallery')
        btn_7 = types.InlineKeyboardButton('Скільки я можу заробити?', callback_data='mining')
        markup.add(btn_1, btn_2, btn_3, btn_4, btn_5, btn_6, btn_7)
        bot.edit_message_text("Оберіть про що хочете дізнатись😊", call.message.chat.id, call.message.message_id, reply_markup=markup)
    if call.data == "exit_image":
        bot.delete_message(call.message.chat.id, call.message.message_id)
    if call.data == "exit_calc":
        markup = types.InlineKeyboardMarkup()
        btn_1 = types.InlineKeyboardButton('Історія', callback_data='history')
        btn_2 = types.InlineKeyboardButton('Майбутнє', callback_data='future')
        btn_3 = types.InlineKeyboardButton('Хайп', callback_data='hype')
        btn_4 = types.InlineKeyboardButton('Що зараз?', callback_data='current')
        btn_5 = types.InlineKeyboardButton('Світ', callback_data='countries')
        btn_6 = types.InlineKeyboardButton('Важливі люди', callback_data='gallery')
        btn_7 = types.InlineKeyboardButton('Скільки я можу заробити?', callback_data='mining')
        markup.add(btn_1, btn_2, btn_3, btn_4, btn_5, btn_6, btn_7)
        bot.delete_message(call.message.chat.id, call.message.message_id-2)
        bot.delete_message(call.message.chat.id, call.message.message_id-1)
        bot.delete_message(call.message.chat.id, call.message.message_id)

def scroll_handler(call, bot):
    markup = types.InlineKeyboardMarkup()
    btn_3 = types.InlineKeyboardButton("➡️", callback_data="right")
    btn_2 = types.InlineKeyboardButton("Повернутись назад", callback_data="exit_image")
    btn_1 = types.InlineKeyboardButton("⬅️", callback_data="left")
    markup.add(btn_1, btn_2, btn_3)
    current = gallery_keys.get(call.message.caption.split()[-1])
    if call.data=="right":
        nxt = (current+1)%8
    elif call.data=="left":
        nxt = (current-1)%8
    with open(gallery_images.get(nxt), 'rb') as photo_file:
        bot.edit_message_media(media=types.InputMediaPhoto(photo_file, caption=gallery_text.get(nxt)), chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=markup)
def main_handler(call, bot):
    if call.data == "history":
        markup = types.InlineKeyboardMarkup()
        btn_1 = types.InlineKeyboardButton("Повернутись назад", callback_data="exit_text")
        markup.add(btn_1)
        bot.edit_message_text("History blabla", call.message.chat.id, call.message.message_id, reply_markup=markup)
    if call.data == "future":
        markup = types.InlineKeyboardMarkup()
        btn_1 = types.InlineKeyboardButton("Повернутись назад", callback_data="exit_text")
        markup.add(btn_1)
        bot.edit_message_text("Future blabla", call.message.chat.id, call.message.message_id, reply_markup=markup)
    if call.data == "hype":
        markup = types.InlineKeyboardMarkup()
        btn_1 = types.InlineKeyboardButton("Повернутись назад", callback_data="exit_text")
        markup.add(btn_1)
        bot.edit_message_text("Hype blabla", call.message.chat.id, call.message.message_id, reply_markup=markup)
    if call.data == "current":
        markup = types.InlineKeyboardMarkup()
        btn_1 = types.InlineKeyboardButton("Повернутись назад", callback_data="exit_text")
        markup.add(btn_1)
        usd, uah = get_price.get_bitcoin_price()
        bot.edit_message_text(f"Realtime price in dollars - {usd}, hrivnas - {uah}\nblabla", call.message.chat.id, call.message.message_id, reply_markup=markup)
    if call.data == "countries":
        markup = types.InlineKeyboardMarkup()
        btn_1 = types.InlineKeyboardButton("Повернутись назад", callback_data="exit_image")
        markup.add(btn_1)
        msg = bot.send_message(call.message.chat.id, f"Countries blabla",  reply_markup=None)
        with open('emoti.jpg', 'rb') as photo_file:
            bot.edit_message_media(media=types.InputMediaPhoto(photo_file, caption="Countries blabla"), chat_id=msg.chat.id, message_id=msg.message_id, reply_markup=markup)
    if call.data == "gallery":
        markup = types.InlineKeyboardMarkup()
        btn_3 = types.InlineKeyboardButton("➡️", callback_data="right")
        btn_2 = types.InlineKeyboardButton("Повернутись назад", callback_data="exit_image")
        btn_1 = types.InlineKeyboardButton("⬅️", callback_data="left")
        markup.add(btn_1, btn_2, btn_3)
        msg = bot.send_message(call.message.chat.id, " ",  reply_markup=None)
        with open('emoti.jpg', 'rb') as photo_file:
            bot.edit_message_media(media=types.InputMediaPhoto(photo_file, caption="Person 1"), chat_id=msg.chat.id, message_id=msg.message_id, reply_markup=markup)

