import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from groq import AsyncGroq

TOKEN = "ВАШ_TELEGRAM_ТОКЕН"
GROQ_KEY = "ВАШ_GROQ_API_KEY"

bot = Bot(token=TOKEN)
dp = Dispatcher()
client = AsyncGroq(api_key=GROQ_KEY)

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("Привет! Я ИИ-ассистент на Groq. Задай мне вопрос!")

@dp.message()
async def ai_answer(message: types.Message):
    try:
        response = await client.chat.completions.create(
            model="llama-3.1-8b-instant",  # или "mixtral-8x7b-32768"
            messages=[{"role": "user", "content": message.text}]
        )
        answer = response.choices[0].message.content
        await message.answer(answer)
    except Exception as e:
        await message.answer("Ошибка. Попробуй позже.")
        print(e)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())