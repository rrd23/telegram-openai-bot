# Telegram AI Bot

Telegram бот на базе AI для обработки описаний товаров с использованием OpenAI API.

## Описание

Этот бот использует aiogram 3.x и OpenAI API для обработки сообщений пользователей. Бот запоминает историю диалога и может обрабатывать описания товаров.

## Требования

- Python 3.12+
- Docker и Docker Compose
- Telegram Bot Token
- OpenAI API Key

## Установка

1. Клонируйте репозиторий:
```bash
git clone <repository-url>
cd bot
```

2. Создайте файл `.env` в корне проекта:
```env
TELEGRAM_TOKEN=your_telegram_bot_token
OPENAI_API_KEY=your_openai_api_key
MAX_HISTORY=10
```

3. Запустите бота с помощью Docker Compose:
```bash
docker-compose up -d
```

## Использование

1. Найдите вашего бота в Telegram
2. Отправьте команду `/start` для начала работы
3. Отправляйте описания товаров боту

## Структура проекта

```
bot/
├── main.py              # Точка входа приложения
├── handlers.py          # Обработчики сообщений
├── config.py            # Конфигурация и переменные окружения
├── memory.py            # Управление историей диалогов
├── openai_client.py     # Клиент для работы с OpenAI API
├── prompt.py            # Системный промпт
├── requirements.txt     # Зависимости Python
├── Dockerfile           # Конфигурация Docker образа
└── docker-compose.yml   # Конфигурация Docker Compose
```

## Переменные окружения

- `TELEGRAM_TOKEN` - токен Telegram бота (обязательно)
- `OPENAI_API_KEY` - ключ API OpenAI (обязательно)
- `MAX_HISTORY` - максимальное количество сообщений в истории (по умолчанию: 10)

## Разработка

Для локальной разработки без Docker:

```bash
pip install -r requirements.txt
python main.py
```

## Лицензия

MIT

