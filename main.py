import requests
import telebot
from telebot import types

token = ""
weather_API = ''
bot = telebot.TeleBot(token)
def get_weather(city):
    url =f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={weather_API}"
    response = requests.get(url).json()
    print(response)
    temperature = int(response['main']['temp'])-273.15
    # round(temperature, 2)# залишає тільки два знаки після крапки
    return  round(temperature, 2)

@bot.message_handler(commands=['start'])
def description(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton('Kyiv',callback_data='kyiv'))
    markup.add(types.InlineKeyboardButton('Odessa',callback_data='odessa'))
    markup.add(types.InlineKeyboardButton('Lviv',callback_data='lviv'))
    bot.send_message(message.chat.id,"Choose the city", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    bot.send_message(call.message.chat.id, f"Температура в {call.data} {get_weather(call.data)} градусів цельсія")
bot.infinity_polling()