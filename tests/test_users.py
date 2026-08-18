import pytest
from tests.conftest import register_and_login, register, login

### === Тестируем обычного пользователя ===

async def test_user_data(client):
    '''Проверяем, что у пользователя есть доступ к своим данным'''
    token = await register_and_login(client, "users@mail.com")

    response = await client.get("/words/me", headers={"Authorization": f"Bearer {token}"})

    assert response.status_code == 200
    assert response.json()["email"] == "users@mail.com"

    # Получаем все слова польователя
    await client.post("/words", json={"word": "test", "translation": "test"}, headers={"Authorization": f"Bearer {token}"})
    response = await client.get("/words", headers={"Authorization": f"Bearer {token}"})

    assert response.status_code == 200


async def test_user_not_admin(client):
    '''Проверяем, что у пользователя нет доступа к ручкам администратора'''
    token = await register_and_login(client, "users@mail.com")

    response = await client.get("/admin/users", headers={"Authorization": f"Bearer {token}"})

    assert response.status_code == 403