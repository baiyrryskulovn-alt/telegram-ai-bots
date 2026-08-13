import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage

# ===== НАСТРОЙКИ =====
TOKEN = "ВАШ_TELEGRAM_ТОКЕН"
ADMIN_ID = 123456789 

bot = Bot(token=TOKEN)
storage = MemoryStorage()
dp = Dispatcher(storage=storage)

# ===== СОСТОЯНИЯ =====
class Booking(StatesGroup):
    name = State()
    phone = State()
    service = State()

# ===== ОБРАБОТЧИКИ =====
@dp.message(Command("start"))
async def start(message: types.Message, state: FSMContext):
    await message.answer("👋 Добро пожаловать!\n\nКак вас зовут?")
    await state.set_state(Booking.name)

@dp.message(Booking.name)
async def get_name(message: types.Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer("📱 Ваш номер телефона?")
    await state.set_state(Booking.phone)

@dp.message(Booking.phone)
async def get_phone(message: types.Message, state: FSMContext):
    await state.update_data(phone=message.text)
    await message.answer("💇 Какая услуга вам нужна?")
    await state.set_state(Booking.service)

@dp.message(Booking.service)
async def get_service(message: types.Message, state: FSMContext):
    data = await state.get_data()
    name = data['name']
    phone = data['phone']
    service = message.text

    # Отправляем заявку админу
    admin_text = (
        f"🆕 Новая запись!\n\n"
        f"👤 Имя: {name}\n"
        f"📱 Телефон: {phone}\n"
        f"💼 Услуга: {service}\n"
        f"🆔 ID клиента: {message.from_user.id}"
    )
    await bot.send_message(ADMIN_ID, admin_text)

    # Подтверждаем клиенту
    await message.answer(
        f"✅ Запись принята!\n\n"
        f"Имя: {name}\n"
        f"Телефон: {phone}\n"
        f"Услуга: {service}\n\n"
        f"Мы свяжемся с вами для подтверждения!"
    )
    await state.clear()

# ===== ЗАПУСК =====
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())