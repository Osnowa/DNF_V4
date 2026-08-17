from fastapi import APIRouter, HTTPException, status
from database.db import SessionDep
from database.repositories.words_repositories import Words_Repositories
from schemas import WordAdd, WordGet, Update_Word, SUserOut
from auth.dependencies import CurrentUserDep
import logging

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/words",
    tags=["слова"]
)


@router.get("/me", response_model=SUserOut)
async def get_me(current_user: CurrentUserDep):
    logger.info('Заходим в ручку получения информации о пользователе')
    return current_user


@router.get("/", response_model=list[WordGet])
async def get_words(session: SessionDep, current_user: CurrentUserDep):
    '''Получаем все слова'''
    logger.info('Заходим в ручку получения слов')
    user = current_user.id # получаем user.id
    words = await Words_Repositories(session).get_words(user)
    return words


@router.get("/{word_id}", response_model=WordGet)
async def get_word(word_id: int, session: SessionDep, current_user: CurrentUserDep):
    '''Получаем 1 слово'''
    logger.info('Заходим в ручку получения слова')
    user = current_user.id
    word = await Words_Repositories(session).get_word(word_id, user)
    if word:
        return word
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Слово не найдено")


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=WordGet)
async def add_word(word_get: WordAdd, session: SessionDep, current_user: CurrentUserDep):
    '''Добавляем слово'''
    logger.info('Заходим в ручку добавления слова')
    user = current_user.id
    word = await Words_Repositories(session).add_word(word_get, user)
    return word


@router.patch("/{word_id}", response_model=WordGet)
async def update_word(word_id: int, word_get: Update_Word, session: SessionDep, current_user: CurrentUserDep):
    """Обновляем слово"""
    logger.info('Заходим в ручку обновления слова')
    user = current_user.id
    word = await Words_Repositories(session).patch_word(word_id, word_get, user)
    if word:
        return word
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Слово не найдено")


@router.delete("/{word_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_word(word_id: int, session: SessionDep, current_user: CurrentUserDep):
    '''Удаляем слово'''
    logger.info('Заходим в ручку удаления слова')
    user = current_user.id
    result = await Words_Repositories(session).delete_word(word_id, user)
    if result:
        return None
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Слово не найдено")


@router.delete("/", status_code=status.HTTP_204_NO_CONTENT)
async def delete_all_words(session: SessionDep, current_user: CurrentUserDep):
    '''Удаляем все слова'''
    logger.info('Заходим в ручку удаления всех слов')
    user = current_user.id
    await Words_Repositories(session).delete_all_words(user)
    return None


