'''Сброс Базы данных'''
import asyncio
from init_db import init_orm, drop_orm, close_orm


async def reset_database():
    try:
        print("Начинаем сброс Базы данных...")
        await drop_orm()
        await init_orm()
        print("База данных успешно сброшена!")
    except Exception as err:
        print(f"Ошибка: {err}")
    finally:
        await close_orm()


if __name__ == "__main__":
    asyncio.run(reset_database())




