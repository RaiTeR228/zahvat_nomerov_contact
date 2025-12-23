from telethon import TelegramClient
from telethon.tl.functions.contacts import GetContactsRequest
import csv

# Ваши данные от Telegram API
api_id = ''
api_hash = ''
phone_number = ''#без плюса(+)

# Создаем клиент Telegram
client = TelegramClient('session_name', api_id, api_hash, system_version="4.16.30-vxCUSTOM")

async def main():
    # Подключаемся к Telegram
    await client.start(phone_number)

    # Получаем список контактов
    contacts = await client(GetContactsRequest(hash=0))

    # Открываем CSV файл для записи
    with open('telegram_contacts.csv', mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        # Записываем заголовки
        writer.writerow(['Phone', 'Username', 'First Name', 'Last Name'])

        # Проходим по каждому контакту
        for user in contacts.users:
            phone = user.phone if user.phone else ''
            username = user.username if user.username else ''
            first_name = user.first_name if user.first_name else ''
            last_name = user.last_name if user.last_name else ''

            # Записываем данные в CSV
            writer.writerow([phone, username, first_name, last_name])

    print("Данные успешно сохранены в telegram_contacts.csv")

# Запускаем скрипт
with client:
    client.loop.run_until_complete(main())