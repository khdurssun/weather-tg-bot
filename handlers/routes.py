
from aiogram import Router
from aiogram.filters import Command, CommandObject, CommandStart
from aiogram.types import Message

from config import settings
from weather_logics import WeatherError, get_weather_by_city

router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(f"Привет, {message.from_user.full_name}!\nЯ бот который подскажет тебе какая погода сейчас в твоем городе!\nПросто введит /city [название_города].")


@router.message(Command("city"))
async def cmd_weather(message: Message, command: CommandObject):
    city = (command.args).strip()

    try:
        text = await get_weather_by_city(
            city=city,
            api_key=settings.WEATHER_API_KEY.get_secret_value(),
        )
    except WeatherError as err:
        await message.answer(str(err))
        return

    await message.answer(text)



@router.message()
async def error_message(message: Message):
    await message.answer("Упс! Неверная команда, попробуй еще раз.")