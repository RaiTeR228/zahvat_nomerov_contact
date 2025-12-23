from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from aiogram.utils.markdown import hbold
from telethon import TelegramClient
import asyncio

# Данные для Telethon
api_id = ''
api_hash = ''
phone_number = ''#без плюса(+)

# Токен вашего бота
BOT_TOKEN = ''

# Инициализация бота и диспетчера
bot = Bot(token=BOT_TOKEN, parse_mode=ParseMode.HTML)
dp = Dispatcher()

# Инициализация клиента Telethon
client = TelegramClient('session_name', api_id, api_hash, system_version="4.16.30-vxCUSTOM")

# Словарь для хранения данных о пользователях
users_data = {}

async def collect_user_info(username):
    """Собирает информацию о пользователе."""
    try:
        user = await client.get_entity(username)
        user_id = user.id
        phone = user.phone if user.phone else 'Нет данных'
        first_name = user.first_name if user.first_name else ''
        last_name = user.last_name if user.last_name else ''
        username = user.username if user.username else 'Нет данных'
        bio = user.bio if hasattr(user, 'bio') else 'Нет данных'
        photo = await client.download_profile_photo(user, file=f"photos/{user_id}.jpg") if user.photo else 'Нет фото'

        # Сохраняем информацию в словарь
        users_data[user_id] = {
            'id': user_id,
            'phone': phone,
            'first_name': first_name,
            'last_name': last_name,
            'username': username,
            'bio': bio,
            'photo': photo,
            'nick_history': [],
            'activity': []
        }

        print(f"Информация о пользователе {username} собрана.")
        return users_data[user_id]
    except Exception as e:
        print(f"Ошибка при сборе информации: {e}")
        return None

@dp.message(Command("add"))
async def add_user(message: Message):
    """Обрабатывает команду /add."""
    username = message.text.split(' ')[1] if len(message.text.split(' ')) > 1 else None
    if not username:
        await message.answer("Укажите username: /add @username")
        return

    await client.start(phone_number)
    user_info = await collect_user_info(username)
    if user_info:
        await message.answer(f"Пользователь {username} добавлен для отслеживания.")
    else:
        await message.answer(f"Не удалось добавить пользователя {username}.")

@dp.message(Command("info"))
async def info_user(message: Message):
    """Обрабатывает команду /info."""
    username = message.text.split(' ')[1] if len(message.text.split(' ')) > 1 else None
    if not username:
        await message.answer("Укажите username: /info @username")
        return

    await client.start(phone_number)
    user_info = await collect_user_info(username)
    if user_info:
        response = (
            f"ID: {hbold(user_info['id'])}\n"
            f"Телефон: {hbold(user_info['phone'])}\n"
            f"Имя: {hbold(user_info['first_name'])}\n"
            f"Фамилия: {hbold(user_info['last_name'])}\n"
            f"Ник: {hbold(user_info['username'])}\n"
            f"Био: {hbold(user_info['bio'])}\n"
            f"Фото: {hbold(user_info['photo'])}\n"
            f"История ников: {hbold(', '.join(user_info['nick_history']))}\n"
            f"Активность: {hbold(len(user_info['activity']))} сообщений"
        )
        await message.answer(response)
    else:
        await message.answer(f"Пользователь {username} не найден.")

async def main():
    """Запуск бота."""
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())