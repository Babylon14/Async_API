from models import Base, engine


async def init_orm():
    '''Создание таблиц в БД'''
    async with engine.begin() as conn:
        try:
            print("Создаем таблицы...")
            await conn.run_sync(Base.metadata.create_all())
            print("Таблицы успешно созданы!")
        except Exception as err:
            print(f"Ошибка при создании таблиц: {err}")
            raise


async def drop_orm():
    '''Удаление всех таблиц из БД'''
    try:
        async with engine.begin() as conn:
            print("Удаляем таблицы...")
            await conn.run_sync(Base.metadata.drop_all())
            print("Таблицы были удалены!")
    except Exception as err:
        print(f"Ошибка при удаления таблиц: {err}")
        raise


async def close_orm():
    '''Закрытие подключения к БД'''
    try:
        await engine.dispose()
        print("Подключение к БД закрыто")
    except Exception as err:
        print(f"Ошибка при закрытии подключения: {err}")
        raise








