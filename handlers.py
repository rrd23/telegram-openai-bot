from aiogram.types import Message
from aiogram.filters import CommandStart
from aiogram import F

from memory import add_message, get_history
from prompt import SYSTEM_PROMPT
from openai_client import get_openai_response

async def start(message: Message):
    await message.answer("👋 Привет! Пиши описание товара.")
    user_id = message.from_user.id
    add_message(user_id, "system", SYSTEM_PROMPT)
    add_message(user_id, "assistant", "Привет! Что за товар?")

async def handle_message(message: Message):
    user_id = message.from_user.id
    user_text = message.text
    add_message(user_id, "user", user_text)
    history = get_history(user_id)
    status_msg = await message.answer("⏳ Обрабатываю...")
    try:
        answer = get_openai_response(history)
        add_message(user_id, "assistant", answer)
        await status_msg.edit_text(answer)
    except Exception as e:
        print("OpenAI error:", e)
        await status_msg.edit_text("❌ Ошибка.")
