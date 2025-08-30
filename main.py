import asyncio
import aiohttp
import datetime


async def get_people(person_id: int):
    with aiohttp.ClientSession() as http_session:
        response = http_session.get(f"https://www.swapi.tech/api/people/{person_id}/")
        json_data = await response.json()


# ТОЧКА ВХОДА
async def main():
    coro_1 = get_people(1)
    coro_2 = get_people(2)
    coro_3 = get_people(3)
    result = await asyncio.gather(coro_1, coro_2, coro_3)
    print(result)


# Запускаем цикл событий
start = datetime.datetime.now()
asyncio.run(main())
print(datetime.datetime.now() - start)


