import pytest
from tests.conftest import register_and_login, register, login

### === Тестируем CRUD слов ===

async def test_add_word(client):
    '''Проверяем, что пользователь может добавить слово и получить его'''
    await register(client, "users@mail.com", "test123")
    token = await login(client, "users@mail.com", "test123")

    response = await client.post(
        "/words", 
        json={"word": "test", "word_translate": "test"}, 
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 201

    response2 = await client.get("/words", headers={"Authorization": f"Bearer {token}"})

    assert response2.status_code == 200

async def test_delete_word(client):
    '''Проверяем, что пользователь может удалить слово'''
    await register(client, "users@mail.com", "test123")
    token = await login(client, "users@mail.com", "test123")

    response = await client.post(
        "/words", 
        json={"word": "test", "word_translate": "test"}, 
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 201

    response1 = await client.get("/words", headers={"Authorization": f"Bearer {token}"})
    word_id = response1.json()[0]["id"]

    assert response1.status_code == 200

    response2 = await client.delete(f"/words/{word_id}", headers={"Authorization": f"Bearer {token}"})

    assert response2.status_code == 204


async def test_patch_word(client):
    '''Проверяем, что пользователь может изменить слово'''
    await register(client, "users@mail.com", "test123")
    token = await login(client, "users@mail.com", "test123")

    response = await client.post(
        "/words", 
        json={"word": "test", "word_translate": "test"}, 
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 201

    response1 = await client.get("/words", headers={"Authorization": f"Bearer {token}"})
    word_id = response1.json()[0]["id"]

    assert response1.status_code == 200

    response2 = await client.patch(f"/words/{word_id}", json={"word": "test2"}, headers={"Authorization": f"Bearer {token}"})

    assert response2.status_code == 200


