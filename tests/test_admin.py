import pytest
from sqlalchemy import select, update

from database.models import User
from tests.conftest import register_and_login, register, login

### === Тестируем admin пользователя ===

async def test_admin_users(client, db):
    '''Проверяем, что у админа есть доступ к ручкам администратора'''
    token = await register_and_login(client, "admin@mail.com") # авторизация админа
    await register(client, "users@mail.com", "test123") # регистрация обычного пользователя

    # выдаем админские права
    await db.execute(
        update(User).where(User.email == "admin@mail.com").values(role="admin")
    )

    response = await client.get("/admin/users", headers={"Authorization": f"Bearer {token}"})

    assert response.status_code == 200
    assert response.json()[0]["email"] == "users@mail.com"

async def test_admin_delete_user(client, db):
    '''Проверяем, что админ может удалить пользователя'''
    token = await register_and_login(client, "admin@mail.com") # авторизация админа
    user_data = await register(client, "users@mail.com", "test123") # регистрация обычного пользователя
    user_id = user_data["id"]

    # выдаем админские права
    await db.execute(
        update(User).where(User.email == "admin@mail.com").values(role="admin")
    )

    response = await client.delete(f"/admin/users/{user_id}", headers={"Authorization": f"Bearer {token}"})

    assert response.status_code == 204

    res = await db.execute(
        select(User).where(User.email == "users@mail.com")
    )

    user = res.scalars().one_or_none()

    assert user is None



async def test_admin_get_words_users(client, db):
    '''Проверяем, что админ может получить все слова пользователей'''
    token = await register_and_login(client, "admin@mail.com") # авторизация админа
    user_data = await register(client, "users@mail.com", "test123") # регистрация обычного пользователя
    user_id = user_data["id"]

    # выдаем админские права
    await db.execute(
        update(User).where(User.email == "admin@mail.com").values(role="admin")
    )

    response = await client.get(f"/admin/users/{user_id}/words", headers={"Authorization": f"Bearer {token}"})

    assert response.status_code == 200