ABDULLAKH MIYMANOV, [26.11.2025 21:57]
import telebot
from telebot import types
import requests
import datetime

---------- ТОКЕНДЕР ----------

TOKEN = "ВАШ_ТОКЕН"
WEATHER_KEY = "ВАШ_WEATHER_API_KEY"

bot = telebot.TeleBot(TOKEN)

---------- БАШКЫ МЕНЮ ----------

def main_menu():
markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
markup.add(
types.KeyboardButton("📋 Моя ферма"),
types.KeyboardButton("🌱 Советы по посадке")
)
markup.add(
types.KeyboardButton("📅 Календарь работ")
)
markup.add(
types.KeyboardButton("🧪 Удобрения и уход"),
types.KeyboardButton("📈 Рост и урожай")
)
markup.add(
types.KeyboardButton("⛅️ Погода")
)
return markup
def get_city_coords(city):
"""Получение координат города для OpenWeather API"""
try:
url = f"http://api.openweathermap.org/geo/1.0/direct?q={city}&limit=1&appid={WEATHER_KEY}"
data = requests.get(url).json()
if not data:
return None
return data[0]["lat"], data[0]["lon"]
except:
return None

def get_current_weather(lat, lon):
"""Текущая погода"""
url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={WEATHER_KEY}&units=metric&lang=ru"
data = requests.get(url).json()
if "main" not in data:
return "Ошибка получения погоды."
temp = data["main"]["temp"]
feels = data["main"]["feels_like"]
desc = data["weather"][0]["description"].capitalize()
wind = data["wind"]["speed"]
return f"🌤 Текущая погода:\n\n🌡 Температура: {temp}°C\n🤔 Ощущается как: {feels}°C\n☁️ Состояние: {desc}\n💨 Ветер: {wind} м/с\n"

def get_forecast(lat, lon):
"""Прогноз на 3 дня"""
url = f"https://api.openweathermap.org/data/2.5/forecast?lat={lat}&lon={lon}&appid={WEATHER_KEY}&units=metric&lang=ru"
data = requests.get(url).json()
if "list" not in data:
return "Ошибка получения прогноза."
forecast_text = "📅 Прогноз на 3 дня:\n\n"
for i in [0, 8, 16]:
item = data["list"][i]
date = item["dt_txt"].split(" ")[0]
temp = item["main"]["temp"]
desc = item["weather"][0]["description"].capitalize()
forecast_text += f"📆 {date}\n🌡 Температура: {temp}°C\n☁️ {desc}\n\n"
return forecast_text

def get_weather_alerts(lat, lon):
"""Предупреждения по погоде"""
url = f"https://api.openweathermap.org/data/3.0/onecall?lat={lat}&lon={lon}&appid={WEATHER_KEY}&units=metric&lang=ru"
data = requests.get(url).json()
alerts = []
hourly = data.get("hourly", [])
for h in hourly[:12]:
if "rain" in h.get("weather", [{}])[0].get("description", ""):
alerts.append("🌧 Возможен дождь в течение 12 часов.")
break
for h in hourly[:12]:
if h.get("temp", 0) >= 30:
alerts.append("🔥 Температура может подняться выше +30°C.")
break
for h in hourly[:12]:
if h.get("temp", 99) <= 0:
alerts.append("❄️ Возможны заморозки ниже 0°C.")
break
if not alerts:
return "✔️ Опасных погодных условий нет."
return "⚠️ Предупреждения:\n\n" + "\n".join("— " + a for a in alerts)

---------- КАЛЕНДАРЬ РАБОТ ----------

def generate_simple_calendar():
"""Готовая справка по месяцам"""
return (
"📄 Готовый календарь работ (12 месяцев / кратко):\n\n"
"🌱 Январь – планирование, семена, ремонт.\n"
"🌱 Февраль – рассада перца/баклажана.\n"
"🌱 Март – томаты, пикировка.\n"
"🌿 Апрель – закаливание, подготовка грядок.\n"
"🌿 Май – высадка рассады.\n"
"🌾 Июнь – удобрение, формирование.\n"
"🌾 Июль – уход, сбор раннего урожая.\n"
"🌾 Август – основной урожай.\n"
"🍁 Сентябрь – осенние культуры.\n"
"🍁 Октябрь – уборка участка.\n"
"❄️ Ноябрь – укрытие растений.\n"
"❄️ Декабрь – анализ сезона, заказ семян."
)

def generate_30_day_plan():
"""Детальный план на 30 дней с примерным временем работы"""
text = "🌱 30-дневный план работ:\n\n"
for day in range(1, 31):
start_hour = 9 + (day % 4)  # Примерное время работы
end_hour = start_hour + 1
text += f"{day}-й день: {start_hour}:00–{end_hour}:00 — Работа на ферме, уход за растениями.\n"
return text

---------- AI-КОНСУЛЬТАНТ ----------

ABDULLAKH MIYMANOV, [26.11.2025 21:57]
PLANT_DATA = {
"Помидор": "🍅 Помидор\nПосев: март\nПикировка: через 2 недели\nУдобрение: азот 1 раз в неделю\nСбор урожая: июль-август",
"Перец": "🌶 Перец\nПосев: февраль\nПикировка: через 3 недели\nУдобрение: фосфор + калий\nСбор урожая: июль-сентябрь",
"Огурец": "🥒 Огурец\nПосев: апрель\nВысадка: май\nПолив: каждый день\nСбор урожая: июнь-август"
}

---------- HANDLERS ----------

@bot.message_handler(commands=['start'])
def start(message):
bot.send_message(message.chat.id, "Привет! Выберите действие:", reply_markup=main_menu())

@bot.message_handler(func=lambda message: message.text == "📅 Календарь работ")
def calendar_menu(message):
markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
markup.add("📄 Готовая справка")
markup.add("🕒 30-дневный подробный план")
markup.add("🔙 Назад")
bot.send_message(message.chat.id, "Выберите тип календаря:", reply_markup=markup)

@bot.message_handler(func=lambda message: message.text == "📄 Готовая справка")
def calendar_simple(message):
bot.send_message(message.chat.id, generate_simple_calendar(), parse_mode="Markdown")

@bot.message_handler(func=lambda message: message.text == "🕒 30-дневный подробный план")
def calendar_30(message):
bot.send_message(message.chat.id, generate_30_day_plan(), parse_mode="Markdown")

@bot.message_handler(func=lambda message: message.text == "🌱 Советы по посадке")
def plant_advice(message):
markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
for plant in PLANT_DATA.keys():
markup.add(plant)
markup.add("🔙 Назад")
bot.send_message(message.chat.id, "Выберите культуру:", reply_markup=markup)

@bot.message_handler(func=lambda message: message.text in PLANT_DATA.keys())
def plant_info(message):
bot.send_message(message.chat.id, PLANT_DATA[message.text], parse_mode="Markdown")

@bot.message_handler(func=lambda msg: msg.text == "🔙 Назад")
def back(message):
bot.send_message(message.chat.id, "Главное меню:", reply_markup=main_menu())

---------- ЗАПУСК БОТА ----------

print("BOT STARTED…")
bot.infinity_polling()