import telebot
from telebot import types
import get_price

gallery_keys = {"🗣 Дональд Трамп": 0, "🥷Сатосі Накамото":1, "🎖Віталік Бутерін":2, "🪙Джефф МакКелеб":3, '♠️Чанпень Чжао “CZ”🎗':4, "🦄Хайден Адамс":5, "☠️Анатолій Яковенко":6, "🏦Майкл Сейлор":7}
gallery_text = {0: '🗣 Дональд Трамп\n"Заяви — і ринок реагує миттєво"\n[Біографія](https://google.com)',
                1: '🥷Сатосі Накамото\n“Ікона цифрових активів”\n[Біографія](https://google.com)',
                2: '🎖Віталік Бутерін\nСпівзасновник Ethereum й “мем серед криптанів”\n[Біографія](https://google.com)',
                3: '🪙Джефф МакКелеб\n"XRP\(Ripple\) прорив 2025 року"\n[Біографія](https://google.com)',
                4: '♠️Чанпень Чжао “CZ”🎗\n"Жовто\-чорна біржа"\n[Біографія](https://google.com)',
                5: '🦄Хайден Адамс\n"Єдиноріг та Токен UNI"\n[Біографія](https://google.com)',
                6: '☠️Анатолій Яковенко\n"Вбивця Ethereum"\n[Біографія](https://google.com)',
                7: '🏦Майкл Сейлор\n"Накопичувач біткоїнів"\n[Біографія](https://google.com)'}

gallery_images = {0:"gallery/1.jpg", 1:"gallery/2.jpg", 2:"gallery/3.jpg", 3:"gallery/4.jpg", 4:"gallery/5.jpg", 5:"gallery/6.jpg", 6:"gallery/7.jpg", 7:"gallery/8.jpg"}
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
    current = gallery_keys.get(call.message.caption.split("\n")[0])
    if call.data=="right":
        nxt = (current+1)%8
    elif call.data=="left":
        nxt = (current-1)%8
    with open(gallery_images.get(nxt), 'rb') as photo_file:
        bot.edit_message_media(media=types.InputMediaPhoto(photo_file, caption=gallery_text.get(nxt), parse_mode="MarkdownV2"), chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=markup)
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
        msg = bot.send_message(call.message.chat.id, "-",  reply_markup=None)
        with open('gallery/1.jpg', 'rb') as photo_file:
            bot.edit_message_media(media=types.InputMediaPhoto(photo_file, caption='🗣 Дональд Трамп\n"Заяви — і ринок реагує миттєво"\n[Біографія](https://google.com)', parse_mode="MarkdownV2"), chat_id=msg.chat.id, message_id=msg.message_id, reply_markup=markup)

