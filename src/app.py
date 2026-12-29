import telebot
import base
import requests
import lingu_api_requests
from random import choice
import database
from random import choice, sample


bot = telebot.TeleBot(base.TOKEN)
print("bot created...")


@bot.message_handler(commands=['start'])
def show_menu_start_bot(message):
    database.add_user(
        message.from_user.id,
        message.from_user.username,
        message.from_user.first_name
    )
    markup = telebot.types.ReplyKeyboardMarkup(
        resize_keyboard = True #برای تنظیم صفحه
    )
    btn1 = telebot.types.KeyboardButton(text='🔍 Search Word')
    btn2 = telebot.types.KeyboardButton(text='🎲 Random Word')
    btn3 = telebot.types.KeyboardButton(text='🧠 Quiz')
    btn4 = telebot.types.KeyboardButton(text='❓ Help')
    markup.add(btn1, btn2, btn3, btn4)

    bot.send_message(
        message.chat.id,
        text= 'سلام! به LinguaBot خوش اومدی.👋💙 \n\n' \
        'لطفا برای شروع یکی از گزینه های زیر رو انتخاب کن:',
        reply_markup=markup
        )


@bot.message_handler(commands=['search'])
@bot.message_handler(func=lambda message: message.text == '🔍 Search Word')
def show_menu_search_word(message):
    msg = bot.send_message(
        message.chat.id,
        " لطفاً کلمه انگلیسی مورد نظرت رو وارد کن:"
    )
    bot.register_next_step_handler(msg, get_word)


def get_word(message):
    word = message.text.strip()
    result = lingu_api_requests.get_word_info(word)
    if result == "ERROR":
        bot.send_message(message.chat.id, "کلمه پیدا نشد!")
        return
    word, final_mean, phonetic_text , audio_url, synonyms, antonyms, example = result


    markup = telebot.types.InlineKeyboardMarkup(row_width=2)

    btn1 = telebot.types.InlineKeyboardButton('🔊 Listen',callback_data=f'listen_{word}')
    btn2 = telebot.types.InlineKeyboardButton('Synonym/Antonym', callback_data=f'synonym_{word}')
    btn3 = telebot.types.InlineKeyboardButton('📖 Example', callback_data=f"example_{word}")
    markup.add(btn1, btn2, btn3)

    bot.send_message(
        message.chat.id,
        f"Word: {word}\n\n"
        f"📖 Definition: {final_mean}\n\n"
        f"🔊 Phonetic: {phonetic_text}",
        reply_markup=markup
    )


@bot.callback_query_handler(func=lambda call: call.data.startswith('listen_'))
def listen_word(call):
    word = call.data.replace('listen_', '')

    result = lingu_api_requests.get_word_info(word)
    if result == "ERROR":
        bot.answer_callback_query(call.id, "خطا در دریافت اطلاعات کلمه")
        return
    word, final_mean, phonetic_text, audio_url, synonyms, antonyms, example = result

    if audio_url:
        bot.send_audio(call.message.chat.id, audio_url)
    else:
        bot.answer_callback_query(call.id, "فایل صوتی برای این کلمه موجود نیست.")
#--------------------------------

@bot.callback_query_handler(func=lambda call: call.data.startswith('synonym_'))
def show_synonyms_antonyms(call):
    word = call.data.replace('synonym_', '')

    result = lingu_api_requests.get_word_info(word)

    if result == "ERROR":
        bot.answer_callback_query(call.id, "خطا در دریافت اطلاعات")
        return

    word, final_mean, phonetic_text, audio_url, synonyms, antonyms, example = result

    if synonyms:
        synonyms_text = ", ".join(synonyms)
    else:
        synonyms_text = "Not Found"

    if antonyms:
        antonyms_text = ", ".join(antonyms)
    else:
        antonyms_text = "Not Found"

    bot.send_message(
        call.message.chat.id,
        f"✅ Synonyms: {synonyms_text}\n\n"
        f"❎ Antonyms: {antonyms_text}"
    )

    bot.answer_callback_query(call.id)
#------------------------------------
@bot.callback_query_handler(func=lambda call: call.data.startswith('example_'))
def show_example(call):
    word = call.data.replace('example_', '')

    result = lingu_api_requests.get_word_info(word)

    if result == "ERROR":
        bot.answer_callback_query(call.id, "خطا در دریافت اطلاعات")
        return

    word, final_mean, phonetic_text, audio_url, synonyms, antonyms, example, persian_meaning = result

    bot.send_message(
        call.message.chat.id,
        f"💡 Example: {example}"
    )

#--------------------------------------
@bot.message_handler(commands=['random'])
@bot.message_handler(func=lambda message: message.text == '🎲 Random Word')
def random_word_handler(message):

    all_words = lingu_api_requests.get_all_words()

    if not all_words:
        bot.send_message(message.chat.id, "هنوز کلمه‌ای در دیتابیس وجود ندارد.")
        return

    random_word = choice(all_words)["word"]

    result = lingu_api_requests.get_word_info(random_word)

    if result == "ERROR":
        bot.send_message(message.chat.id, "خطا در دریافت اطلاعات کلمه!")
        return

    word, final_mean, phonetic_text, audio_url, synonyms, antonyms, example, persian_meaning = result

    bot.send_message(
        message.chat.id,
        f"🎲 Random Word: {word}\n\n"
        f"📖 Meaning: {final_mean}\n\n"
        f"🔊 Phonetic: {phonetic_text}\n\n"
        f"💡 Example: {example}"
    )

#--------------------------------------
@bot.message_handler(func=lambda message: message.text == '❓ Help')
def show_help(message):
    bot.send_message(
        message.chat.id,
        "📚 راهنمای LinguaBot\n\n"
        "🔍 Search Word: جست‌وجوی کلمه انگلیسی\n"
        "🎲 Random Word: دریافت کلمه تصادفی\n"
        "🧠 Quiz: شرکت در آزمون لغات\n\n"
        "دستورات ربات:\n"
        "/start - شروع ربات\n"
        "/search - جست‌وجوی کلمه\n"
        "/random - کلمه تصادفی\n"
        "/help - راهنمای ربات / ایمیل پشتیبانی"
    )

#----------------------------------------
@bot.message_handler(commands=['help'])
def show_help_command(message):
    bot.send_message(
        message.chat.id,
        "📩 در صورت بروز هرگونه مشکل، سؤال یا پیشنهاد، "
        "می‌توانید از طریق ایمیل زیر با ما در ارتباط باشید:\n\n"
        "Email: mahdieh@gmail.com"
    )

#----------------------Q----------------
@bot.message_handler(commands=['quiz'])
@bot.message_handler(func=lambda message: message.text == '🧠 Quiz')
def start_quiz(message):
    words = lingu_api_requests.get_all_words()
    question = choice(words)

    #print(question["persian_meaning"]) #test

    correct_answer = question["persian_meaning"]

    wrong_answers = [
        item["persian_meaning"]
        for item in words
        if item["persian_meaning"] != correct_answer]


    options = sample(wrong_answers, 3)
    options.append(correct_answer)
    options = sample(options, 4)

    quiz_sessions = getattr(start_quiz, "sessions", {}) #یک محل برای نگهداری اطلاعات سؤال‌ها پیدا می‌کنه؛ اگر قبلاً وجود نداشته باشه، یک دیکشنری خالی می‌سازه.
    quiz_sessions[message.chat.id] = { #جواب درست و چهار گزینه رو برای هر کاربر ذخیره می‌کنه.
        "correct_answer": correct_answer,
        "options": options
    }
    start_quiz.sessions = quiz_sessions #اطلاعات رو نگه می‌داره تا بعداً بتونیم بهش دسترسی داشته باشیم.

    markup = telebot.types.InlineKeyboardMarkup(row_width=2)

    for i, option in enumerate(options):
        btn = telebot.types.InlineKeyboardButton(text=option,callback_data=f"quiz_{i}")
        markup.add(btn)

    bot.send_message(
        message.chat.id,
        f"معنی کلمه {question['word']} چیه؟",
        reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data.startswith("quiz_"))
def check_quiz_answer(call):
    sessions = start_quiz.sessions
    chat_id = call.message.chat.id

    index = int(call.data.split("_")[1])
    selected = sessions[chat_id]["options"][index]
    correct = sessions[chat_id]["correct_answer"]

    if selected == correct:
        bot.send_message(chat_id, f"🎉 آفرین! پاسخ درست بود!\n🌟 عالی پیش رفتی!")
    else:
        bot.send_message(chat_id, f"❌ پاسخ اشتباه بود!\n✅ جواب درست: {correct}")

    del sessions[chat_id]

if __name__ == '__main__':
    bot.infinity_polling()