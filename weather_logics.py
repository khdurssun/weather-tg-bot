
import aiohttp


class WeatherError(Exception):
    """Ошибка при получении данных о погоде."""


async def get_weather_by_city(city: str, api_key: str) -> str:
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric",  
        "lang": "ru",
    }
    timeout = aiohttp.ClientTimeout(total=5)

    try:
        async with (
            aiohttp.ClientSession(timeout=timeout) as session,
            session.get(url, params=params) as resp,
        ):
            if resp.status == 404:
                raise WeatherError(f"Город '{city}' не найден.")
            if resp.status != 200:
                raise WeatherError(f"Сервис погоды вернул ошибку ({resp.status}).")
            data = await resp.json()
    except (TimeoutError, aiohttp.ClientError) as err:
        raise WeatherError("Не удалось связаться с сервисом погоды.") from err

    name = data["name"]
    desc = data["weather"][0]["description"]
    temp = round(data["main"]["temp"])
    feels = round(data["main"]["feels_like"])
    humidity = data["main"]["humidity"]

    return (
        f"Погода в {name}: {desc}\n"
        f"Температура: {temp}°C (ощущается как {feels}°C)\n"
        f"Влажность: {humidity}%"
    )

