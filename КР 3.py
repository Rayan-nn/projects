import telebot
import time
import threading

bot = telebot.TeleBot('8701387055:AAHecS4ZdRxuc4yZYWQ8CcaJ3GjvDiK7aWU')

drank_water = 0
water = 2000

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(
        message.chat.id,
        'Добро пожаловать!\n'
        'Я бот напомнающий выпить воду\n'
        'Норма кол-во воды = 2 литра \n'
        'Напиши /setreminder {время в часах}\n'
        'Пример : /setreminder 1 # Настроит упоминание выпить воду каждый 1 час. \n\n'
        'Также после того как ты выпил ты должен написать сколько мл воды ты выпил\n'
        'Напиши /drank {сколько воды выпил в мл}\n'
        'Пример : /drank 250 # Выпил 250 мл воды}\n\n'
        'Также написав /status вы увидитье сколько воды еще нужно выпить. '
    )

def reminder(chat_id, hours):
    while True:
        time.sleep(hours * 3600)
        bot.send_message(chat_id, 'Не забывай пить воду! Выпей стакан воды. ')

@bot.message_handler(commands=['setreminder'])
def set_reminder(message):
    try:
        hours = int(message.text.split()[1])
        thread = threading.Thread(
            target=reminder,
            args=(message.chat.id, hours)
        )
        thread.start()
        bot.send_message(
            message.chat.id,
            f'Напоминание установлено каждые {hours} ч.'
        )
    except:
        bot.send_message(message.chat.id,'Ошибка!! ')

@bot.message_handler(commands=['drank'])
def drank(message):
    global drank_water
    global water
    try:
        amount = int(message.text.split()[1])
        drank_water += amount
        water -= amount
        bot.send_message(message.chat.id, 'Все хорошо.')
    except:
        bot.send_message(message.chat.id, 'Ошибка!!!')

@bot.message_handler(commands=['status'])
def show_status(message):
    if water <= 0:
        bot.send_message(
            message.chat.id,
            'Вы выпили 2 литра. Поздравляю!!'
        )
    else:
        bot.send_message(
            message.chat.id,
            f'Вам осталось выпить еще {water} мл воды.'
        )

bot.infinity_polling()

