import pytest
import pytest_asyncio
from testcontainers.community.postgres import PostgresContainer
from httpx import AsyncClient, ASGITransport
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from main import app
from database.db import get_session, Base

@pytest.fixture(scope="session")
def postgres_container():
    '''Один контейнер на все тесты ! Поднимать контейнер на каждый тест слишком дорого !'''
    with PostgresContainer("postgres:16-alpine") as container:
        yield container 


@pytest_asyncio.fixture(scope="session")
async def engine(postgres_container):
    '''Движок для нашей БД, меняем синхронный на асинхронный'''
    sync_url = postgres_container.get_connection_url() # получаемя синхронный url движка
    async_url = sync_url.replace("postgresql+psycopg2", "postgresql+asyncpg") # меняем синхронный движок на асинхронный
 
    engine = create_async_engine(async_url) # создаем асинхронный движок

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all) # создаем таблицы

    yield engine

    await engine.dispose()


@pytest_asyncio.fixture
async def db(engine):
    '''Сессия для работы с БД'''
    connection = await engine.connect() # создаем соединение
    await connection.begin() # начинаем транзакцию

    session = AsyncSession( # настраиваем сессию
        bind = connection,
        expire_on_commit = False,
        join_transaction_mode="create_savepoint"
    )

    yield session

    await session.close() # закрываем сессию
    await connection.rollback() # откатываем все, что накопилось за тест
    await connection.close() # закрываем соединение


@pytest_asyncio.fixture
async def client(db):
    '''Настраиваем тестовый клиент, меняем зависимости'''
    async def override_get_db(): # переопределяем зависимость
        yield db

    app.dependency_overrides[get_session] = override_get_db

    async with AsyncClient( # настраиваем тестовый клиент
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as c:
        yield c

    app.dependency_overrides = {} # сброс зависимостей, что бы не просочилось в другие тесты



### === Функции помошники для регистрации и авторизации === ###

async def register(client, email: str, password: str) -> dict:
    '''Регистрируем юзера, возвращаем json профиля'''
    response = await client.post(
        "/auth/register",
        json={
            "email": email,
            "password": password
        }
    )

    assert response.status_code == 201, response.text
    return response.json() # id, email

async def login(client, email: str, password: str) -> str:
    '''Стучися в ручку авторизации, получаем токен'''
    response = await client.post(
        "/auth/login",
        json={
            "email": email,
            "password": password
        }
    )

    assert response.status_code == 200, response.text
    return response.json()["access_token"]


async def register_and_login(client, email : str, password : str = "test123") -> str:
    '''Регистрируем и сразу логиним полльзователя, получаем токен'''
    await register(client, email, password)
    return await login(client, email, password)