import asyncio
import logging
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import KeyboardButton, Message, ReplyKeyboardMarkup, ReplyKeyboardRemove
from dotenv import load_dotenv

from bot_fsm import WordTrainerFSM

logging.basicConfig(level=logging.INFO)
fsm = WordTrainerFSM()
dp = Dispatcher()


def build_keyboard(buttons: list[str]):
    if not buttons:
        return ReplyKeyboardRemove()
    rows = [[KeyboardButton(text=label) for label in buttons]]
    return ReplyKeyboardMarkup(keyboard=rows, resize_keyboard=True)


@dp.message(Command("start"))
async def cmd_start(message: Message) -> None:
    response = fsm.handle(message.from_user.id, "/start")
    await message.answer(response.text, reply_markup=build_keyboard(response.buttons))


@dp.message(Command("help"))
async def cmd_help(message: Message) -> None:
    response = fsm.handle(message.from_user.id, "/help")
    await message.answer(response.text, reply_markup=build_keyboard(response.buttons))


@dp.message(F.text)
async def handle_text(message: Message) -> None:
    response = fsm.handle(message.from_user.id, message.text)
    await message.answer(response.text, reply_markup=build_keyboard(response.buttons))


async def main() -> None:
    load_dotenv()
    token = os.getenv("BOT_TOKEN")
    if not token:
        raise RuntimeError(
            "Переменная окружения BOT_TOKEN не задана. "
            "Создайте файл .env по образцу .env.example."
        )
    bot = Bot(token=token)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
