import telebot
from telebot import types

bot = telebot.TeleBot("8319010890:AAFbqeFHv2Q5je_kcSW1x_3LSa5FRPfqncg")

@bot.message_handler(content_types=['new_chat_members'])
def new_chat_members(message):
    bot.reply_to(message, """🤙 <b>Добро</b> <b>пожаловать</b> <b>в</b> <b>группу</b> <b>SUP_TOUR26</b> 🏄‍♂ \n
        <em><b>Посмотри</b></em>: <a href="https://telegra.ph/My-rules-my-life-01-30">правила</a> <a href="https://telegra.ph/My-rules-my-life-01-30">группы</a> и <a href="https://t.me/sup_tourchat/1/35480">навигацию</a> <a href="https://t.me/sup_tourchat/1/35480">в</a> <a href="https://t.me/sup_tourchat/1/35480">чате</a>\n <b><a href="https://t.me/suptour26">Подписывайся</a></b> на наши соц сети <em><b>и</b></em> <em><b>давай</b></em> <em><b>уже</b></em> <em><b>скорее</b></em> <em><b>плавать!</b></em> \n""", parse_mode = "html", disable_web_page_preview=True)
    

bot.polling(none_stop=True)

#bot.send_message
#message.chat.id