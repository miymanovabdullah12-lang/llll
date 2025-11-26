import json
import random
import time 
from pathlip import path
import telebot
from telebot import types 

TOKEN = '8164760835:AAELdnkZge_DZlkrHeva5ibc_dxkp-_TJrI'
ADMINS = [975614]
DATA_FILE = Path("data.json")

bot = telebot.Telebot(TOKEN)
#----------------stete-----------------
#structure: users[user_id] = {
# "name": str,
# "coins": int,
# "items": {"pation":2, "sword":1},
# "xp": int,
# "level": int,
# "hp": int,
# "max_hp":int
# }
data = {"users": {}, "broadcast_waiting": {}}
#--------------persistence---------------

def load_data():
    global data
    if DATA_FILE.exists():
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
        except Exception:
            print("Не удалось загрузить data.json -создаум новый.")
            data = {"users": {}, "broadcast_waiting": {}}
    else:
        data = {"users": {}, "broadcast_waiting": {}}

def save_data():
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print("Ошибка сохранения:", e)

def get_user(uid, tg_user=None):
    users = data.setdefault("users", {})
    if str(uid) not in users:
        users[str(uid)] = {
            "name": (tg_user.first_name if tg_user else "Player"),
            "coins": 10,
            "items": {"potion": 1}, 
            "xp": 0,
            "level": 1,
            "max_hp": 30,
            "hp": 30,
            "wins": 0,
            "losses": 0
        }
        save_data()
    return users[str(uid)]

def level_for_xp(xp):
    return xp // 100 + 1

def maybe_level_up(user):
    new_level = level_for_xp(user["xp"])
    if new_level > user["level"]:
        gained = new_level - user["level"]
        user["level"] = new_level
        bonus = 5 * gained 
        user["coins"] += bonus
        return True, gained, bonus
    return False, 0, 0

def main_menu_kb():
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.row("🧍 Профиль", "🎮 Бои")
    kb.row("🛒 Магазин", "🎁 Квесты")
    kb.row("ℹ Инфо")
    return kb

def shop_inline():
    kb = types.InlineKeyboardMarkup()
    kb.add(types.InlineKeyboardButton("🗡 Меч (+atk) — 7", callback_data="buy_sword"))
    kb.add(types.InlineKeyboardButton("🧪 Зелье лечения (+hp) — 5", callback_data="buy_potion"))
    kb.add(types.InlineKeyboardButton("💊 Большое зелье (+hp 30) — 12", callback_data="buy_big_potion"))
    return kb

def quests_inline():
    kb = types.InlineKeyboardMarkup()
    kb.add(types.InlineKeyboardButton("🌲 Прогулка в лес (+5 coins, +10 xp)", callback_data="quest_forest"))
    kb.add(types.InlineKeyboardButton("🗺 Охота (+10 coins, +25 xp)", callback_data="quest_hunt"))
    return kb

def battle_action_kb():
    kb = types.InlineKeyboardMarkup()
    kb.add(types.InlineKeyboardButton("⚔️ Атаковать", callback_data="battle_attack"))
    kb.add(types.InlineKeyboardButton("🛡 Защититься", callback_data="battle_defend"))
    kb.add(types.InlineKeyboardButton("💖 Использовать зелье", callback_data="battle_potion"))
    return kb

def admin_kb():
    kb = types.InlineKeyboardMarkup()
    kb.add(types.InlineKeyboardButton("📣 Рассилка", callback_data="admin_broadcast"))
    kb.add(types.InlineKeyboardButton("📊 Статистика", callback_data="admin_stats"))
    return kb

battles = {}

def start_battle_for(uid):
    user = get_user(uid)
    # сброс хп входа в бой: если hp <=0, восстановим до max
    if user["hp"] <= 0:
        user["hp"] = user["max_hp"]
    # создаём противника
    enemy = {
        "name": "Гоблин",
        "hp": 20 + user["level"] * 2,
        "atk": 4 + user["level"] // 2
    }
    battles[str(uid)] = {
        "player_hp": user["hp"],
        "player_max": user["max_hp"],
        "enemy": enemy,
        "player_defending": False
    }
    save_data()
    return battles[str(uid)]






