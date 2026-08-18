from fastapi import HTTPException, status

from database.models import DBWords, User
from database.db import AsyncSession
from sqlalchemy import select, delete
from database.repositories.words_repositories import Words_Repositories

import logging

logger = logging.getLogger(__name__)

class Admin_Repositories:
    '''Работа с БД с правами администратора'''
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_all_users(self):
        '''Получаем всех пользователей (id, email)'''
        stmt = select(User)
        result = await self.session.execute(stmt)
        return result.scalars().all()

    async def get_user(self, user_id: int):
        '''Получаем пользователя'''
        stmt = select(User).where(User.id == user_id)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def delete_user(self, user_id: int):
        '''Удаляем пользователя'''
        user = await self.get_user(user_id)
        if not user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Пользователь не найден")

        stmt = delete(User).where(User.id == user_id)
        await self.session.execute(stmt)
        await self.session.commit()

    async def get_all_words_users(self, user_id: int):
        '''Получаем все слова конкретного пользователя'''
        words = await Words_Repositories(self.session).get_words(user_id)
        return words