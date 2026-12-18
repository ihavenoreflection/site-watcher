
import os
import requests
from datetime import datetime

# Настройки из GitHub Secrets
BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")
SITE_URL = os.getenv("SITE_URL")


def send_message(message):
    """Отправка уведомления в Telegram."""
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    data = {
        "chat_id": CHAT_ID,
        "text": message
    }

    response = requests.post(url, json=data, timeout=15)
    response.raise_for_status()

    print("Сообщение успешно отправлено в Telegram")


def check_website():
    """Проверка доступности сайта."""

    current_time = datetime.now().strftime("%d.%m.%Y %H:%M:%S")

    try:
        response = requests.get(
            SITE_URL,
            timeout=15,
            headers={"User-Agent": "SiteWatcher/1.0"}
        )

        status_code = response.status_code

        print(f"Проверка сайта: {SITE_URL}")
        print(f"HTTP-статус: {status_code}")

        if 200 <= status_code < 400:
            print("Сайт доступен")

        else:
            print("Обнаружена ошибка сайта")

            message = (
                "⚠️ САЙТ НЕДОСТУПЕН!\n\n"
                f"Адрес: {SITE_URL}\n"
                f"HTTP-статус: {status_code}\n"
                f"Время проверки: {current_time}"
            )

            send_message(message)

    except requests.RequestException as error:
        print(f"Ошибка соединения: {error}")

        message = (
            "🚨 САЙТ НЕ ОТВЕЧАЕТ!\n\n"
            f"Адрес: {SITE_URL}\n"
            f"Причина: {str(error)[:500]}\n"
            f"Время проверки: {current_time}"
        )

        send_message(message)


if __name__ == "__main__":
    if not BOT_TOKEN or not CHAT_ID or not SITE_URL:
        raise ValueError("Не заданы необходимые настройки!")

    check_website()
