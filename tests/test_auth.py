import pytest
from sqlalchemy import select
from database.models import User
from tests.conftest import register_and_login, register, login
from auth.service import decode_access_token


# === Тесты на регистрацию и авторизацию === #

async def test_register(client, db):
    '''Регистрация пользователя'''
    response = await client.post(
        "/auth/register", 
        json={"email": "a@b.com", "password": "test123"}
    )

    assert response.status_code == 201

    # Проверяем запись в БД

    res = await db.execute(select(User).where(User.email == "a@b.com"))
    user = res.scalars().one_or_none()

    assert user is not None
    assert user.email == "a@b.com"
    assert user.hashed_password != "test123"


async def test_login(client):
    '''Авторизация пользователя (успешная)'''
    await register(client, "a@b.com", "test123")

    response = await client.post(
        "/auth/login", 
        json={"email": "a@b.com", "password": "test123"}
    )

    assert response.status_code == 200

    # Проверяем, что токен получен и он валиден

    token = response.json()["access_token"]
    assert decode_access_token(token) is not None

async def test_login_error(client):
    '''Авторизация пользователя (не верный email или пароль)'''
    await register(client, "a@b.com", "test123")

    response = await client.post(
        "/auth/login", 
        json={"email": "a@b.com", "password": "wrong_password"}
    )

    assert response.status_code == 401

async def test_request_not_jwt(client):
    '''Запрос без JWT'''
    response = await client.get("/words/me")

    assert response.status_code == 401


async def test_request_notvalid_jwt(client):
    '''Запрос с не валидным JWT'''
    response = await client.get("/words/me", headers={"Authorization": "Bearer wrong_token"})

    assert response.status_code == 401