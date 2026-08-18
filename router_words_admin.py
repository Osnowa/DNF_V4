import logging
from typing import List

from fastapi import APIRouter, HTTPException, status

from database.db import SessionDep
from schemas import SUserOut, WordGet

from auth.dependencies import AdminDep

from database.repositories.admin_repository import Admin_Repositories

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/admin",
    tags=["админка"]
)

@router.get("/users", response_model=List[SUserOut], status_code=status.HTTP_200_OK)
async def get_all_users(session: SessionDep, current_admin: AdminDep):
    users = await Admin_Repositories(session).get_all_users()
    return users

@router.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: int, session: SessionDep, current_admin: AdminDep):
    await Admin_Repositories(session).delete_user(user_id)
    return

@router.get("/users/{user_id}/words", response_model=List[WordGet], status_code=status.HTTP_200_OK)
async def get_all_words_users(user_id: int, session: SessionDep, current_admin: AdminDep):
    '''Получаем все слова конкретного пользователя'''
    words = await Admin_Repositories(session).get_all_words_users(user_id)
    return words