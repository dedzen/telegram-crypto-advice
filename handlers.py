import telebot
from telebot import types
import get_price

gallery_keys = {"🗣 Дональд Трамп": 0, "🥷Сатосі Накамото":1, "🎖Віталік Бутерін":2, "🪙Джефф МакКелеб":3, '♠️Чанпень Чжао “CZ”🎗':4, "🦄Хайден Адамс":5, "☠️Анатолій Яковенко":6, "🏦Майкл Сейлор":7}
gallery_text = {0: '🗣 Дональд Трамп\n"Заяви — і ринок реагує миттєво"\n[Біографія](https://github.com/dedzen/telegram-crypto-advice/blob/master/biographies/Donald_John_Trump.pdf)',
                1: '🥷Сатосі Накамото\n“Ікона цифрових активів”\n[Біографія](https://github.com/dedzen/telegram-crypto-advice/blob/master/biographies/Satoshi_Nakamoto.pdf)',
                2: '🎖Віталік Бутерін\nСпівзасновник Ethereum й “мем серед криптанів”\n[Біографія](https://github.com/dedzen/telegram-crypto-advice/blob/master/biographies/Vitalik_Buterin.pdf)',
                3: '🪙Джефф МакКелеб\n"XRP\(Ripple\) прорив 2025 року"\n[Біографія](https://github.com/dedzen/telegram-crypto-advice/blob/master/biographies/Jed_McCaled.pdf)',
                4: '♠️Чанпень Чжао “CZ”🎗\n"Жовто\-чорна біржа"\n[Біографія](https://github.com/dedzen/telegram-crypto-advice/blob/master/biographies/Changpeng_Zhao.pdf)',
                5: '🦄Хайден Адамс\n"Єдиноріг та Токен UNI"\n[Біографія](https://github.com/dedzen/telegram-crypto-advice/blob/master/biographies/Hayden_Adams.pdf)',
                6: '☠️Анатолій Яковенко\n"Вбивця Ethereum"\n[Біографія](https://github.com/dedzen/telegram-crypto-advice/blob/master/biographies/Anatoly_Yakovenko)',
                7: '🏦Майкл Сейлор\n"Накопичувач біткоїнів"\n[Біографія](https://github.com/dedzen/telegram-crypto-advice/blob/master/biographies/Michael_Saylor.pdf)'}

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
        s = """Історія крипти почалася задовго до 2009 року. Ще наприкінці 1980-х виник рух Сайферпанків (Cypherpunks). Вони виступали за децентралізацію, індивідуальну автономію та рішучий опір централізованому державному або корпоративному нагляду. Мета руху була чітко артикульована у "Маніфесті Сайферпанка" Джона Г'юза: "Ми, Сайферпанки, присвячені створенню анонімних систем. Ми захищаємо нашу приватність криптографією, анонімними системами пересилання пошти, цифровими підписами та електронними грошима". Вплив цього руху є фундаментальним, оскільки він заклав ідеологічну основу, де математична довіра, забезпечена криптографією повинна стояти вище довіри до політичних та централізованих інституцій."""
        bot.edit_message_text(s, call.message.chat.id, call.message.message_id, reply_markup=markup)
    if call.data == "future":
        markup = types.InlineKeyboardMarkup()
        btn_1 = types.InlineKeyboardButton("Повернутись назад", callback_data="exit_text")
        markup.add(btn_1)
        s = """Дехто порівнює темпи розвитку криптовалюти з розвитком інтернету у 1990-роках, і буде у цьому правий. Завдяки смарт-контрактам(Ethereum), майбутнє - це DeFi банки(без банкірів) та блокчейни, які вже зараз працюють зі швидкістю Visa. Завдяки своїй захищеності та надійності, великі корпорації почали купувати криптовалюти, аби забезпечити себе резервними фондами. Це в свою чергу вселяє додаткову віру у криптовалюти у звичайних людей та бізнесменів, які активно починають інвестувати свої гроші та підвищувати популярність цього напряму.
Загальна тенденція така: дедалі більша частина людей починає цікавитися криптою, наслідком чого є хвиля популярності, яка стає все більшою.
Усі вищезгадані фактори призводять нас до низки перспектив: 
Інтеграція крипти в банки, фонди, країни
Захист від інфляції
Кредити без банків
Легалізація у світі
Обмежена емісія(21 млн)"""
        bot.edit_message_text(s, call.message.chat.id, call.message.message_id, reply_markup=markup)
    if call.data == "hype":
        markup = types.InlineKeyboardMarkup()
        btn_1 = types.InlineKeyboardButton("Повернутись назад", callback_data="exit_text")
        markup.add(btn_1)
        bot.edit_message_text("Перший хайп навколо Bitcoin був пов’язаний із різкими коливаннями ціни та ранньою спекуляцією. Важливу роль у поширенні криптовалюти відіграли даркнет-ринки, які продемонстрували її практичну корисність поза традиційною фінансовою системою. Подальші економічні кризи посилили інтерес до Bitcoin як альтернативного активу. Це сприяло формуванню уявлення про криптовалюту як незалежний фінансовий інструмент.", call.message.chat.id, call.message.message_id, reply_markup=markup)
    if call.data == "current":
        markup = types.InlineKeyboardMarkup()
        btn_1 = types.InlineKeyboardButton("Повернутись назад", callback_data="exit_text")
        markup.add(btn_1)
        usd, uah = get_price.get_bitcoin_price()
        bot.edit_message_text(f"Зараз криптовалюти є дуже потужним інструментом для накопичення капіталів та здійснення фінансових операцій. Вони функціонують на основі децентралізованих мереж, тому фактично уряди не можуть напряму здійснювати контроль над криптовалютами, через що вони і стали популярними . У сучасній економіці криптовалюти розглядаються як окремий клас цифрових активів, що може виконувати інвестиційну функцію та використовуватися як альтернативний засіб збереження вартості.\n\n А ось ціна біткоіна на цю хвилину: {usd}$ або {uah}₴", call.message.chat.id, call.message.message_id, reply_markup=markup)
    if call.data == "countries":
        markup = types.InlineKeyboardMarkup()
        btn_1 = types.InlineKeyboardButton("Повернутись назад", callback_data="exit_image")
        markup.add(btn_1)
        msg = bot.send_message(call.message.chat.id, f"Countries blabla",  reply_markup=None)
        with open('gallery/countries.png', 'rb') as photo_file:
            bot.edit_message_media(media=types.InputMediaPhoto(photo_file, caption="Біткоін та крипловалюти почали поширюватись із США, Великобританії та Німеччини, в яких і було започатковано цей рух. Після появи перших великих обмінників у 2014-2017 популярність приходить до Японії, Південної Кореї, Китаю (До заборони) та Східної Європи. У 2017 почались перші спроби врегулювання Біткоіна на державному рівні від США та ЄС. Першою країною що зробила криптовалюту офіційним способом оплати був Сальвадор у 2021. \nСьогодні у більшості країн знають та користуються Біткоіном, а Україна навіть входить у топ 3 країн по відношенню користувачів криптовалюти до населення; це - 12.7%."), chat_id=msg.chat.id, message_id=msg.message_id, reply_markup=markup)
    if call.data == "gallery":
        markup = types.InlineKeyboardMarkup()
        btn_3 = types.InlineKeyboardButton("➡️", callback_data="right")
        btn_2 = types.InlineKeyboardButton("Повернутись назад", callback_data="exit_image")
        btn_1 = types.InlineKeyboardButton("⬅️", callback_data="left")
        markup.add(btn_1, btn_2, btn_3)
        msg = bot.send_message(call.message.chat.id, "-",  reply_markup=None)
        with open('gallery/1.jpg', 'rb') as photo_file:
            bot.edit_message_media(media=types.InputMediaPhoto(photo_file, caption='🗣 Дональд Трамп\n"Заяви — і ринок реагує миттєво"\n[Біографія](https://github.com/dedzen/telegram-crypto-advice/blob/master/biographies/Donald_John_Trump.pdf)', parse_mode="MarkdownV2"), chat_id=msg.chat.id, message_id=msg.message_id, reply_markup=markup)

