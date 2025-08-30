import asyncio
import aiohttp
import datetime
from more_itertools import chunked


MAX_REQUESTS = 5

async def get_people(person_id: int, http_session):
        response = await http_session.get(f"https://www.swapi.tech/api/people/{person_id}/")
        json_data = await response.json()

        return json_data


# ТОЧКА ВХОДА
async def main():
    async with aiohttp.ClientSession() as http_session:
        for chunk in chunked(range(1, 85), MAX_REQUESTS):
            coros_list = [get_people(chunk_id, http_session) for chunk_id in chunk] 
            results = await asyncio.gather(*coros_list)
            
            print(results)


# Запускаем цикл событий
start = datetime.datetime.now()
asyncio.run(main())
print(datetime.datetime.now() - start)


