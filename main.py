import asyncio
import aiohttp
import datetime
from more_itertools import chunked

from models import AsyncSession, SwapiPeople
from init_db import init_orm, close_orm


MAX_REQUESTS = 5

async def get_people(person_id: int, http_session):
        response = await http_session.get(f"https://www.swapi.tech/api/people/{person_id}/")
        json_data = await response.json()

        return json_data


# Вставка данных в БД
async def insert_results(people_list: list[dict]):
    async with AsyncSession() as session:
        orm_objects = [] 
        for people in people_list:
            if people.get("message") == "ok" and "result" in people and "properties" in people["result"]:
                props = people["result"]["properties"]

                try:
                    orm_obj = SwapiPeople(
                        id=int(people["result"]["uid"]),
                        name=props.get("name"),
                        gender=props.get("gender"),
                        skin_color=props.get("skin_color"),
                        hair_color=props.get("hair_color"),
                        eye_color=props.get("eye_color"),
                        mass=props.get("mass"),
                        homeworld=props.get("homeworld"),
                        birth_year=props.get("birth_year")
                    )
                    orm_objects.append(orm_obj)

                except (ValueError, KeyError) as err:
                    print(f"Ошибка при обработке персонажа {people.get("result", {}).get("uid", "unknow")}: {err}")
                    continue
        if orm_objects:
            session.add_all(orm_objects)
            await session.commit()


# ТОЧКА ВХОДА
async def main():
    await init_orm()
    async with aiohttp.ClientSession() as http_session:
        for chunk in chunked(range(1, 85), MAX_REQUESTS):
            coros_list = [get_people(chunk_id, http_session) for chunk_id in chunk] 

            results = await asyncio.gather(*coros_list)
            asyncio.create_task(insert_results(results))

    tasks = asyncio.all_tasks()
    current_task = asyncio.current_task()
    tasks.remove(current_task)
    for task in tasks:
        await task

    await close_orm()


# Запускаем цикл событий
start = datetime.datetime.now()
asyncio.run(main())
print(datetime.datetime.now() - start)


