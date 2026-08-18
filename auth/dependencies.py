from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Annotated

from database.db import get_session
from database.models import User
from auth.service import decode_access_token

### === Создаем зависимтость, что бы эндпоинт проверял токен ===

http_bearer = HTTPBearer()

async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(http_bearer),
    session: AsyncSession = Depends(get_session),
) -> User:
    token = credentials.credentials

    # создаем свою ошибку
    exc = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Невалидный токен или пароль",
        headers={"WWW-Authenticate": "Bearer"},
    )

    payload = decode_access_token(token) # получаем служебную информацию из токена
    if not payload:
        raise exc

    user_id = payload.get("sub") # вытаскиваем id пользователя
    if not user_id:
        raise exc

    user = await session.get(User, int(user_id)) # вытаксиваем пользователя из таблицы
    if not user:
        raise exc

    return user


CurrentUserDep = Annotated[User, Depends(get_current_user)] # создаем зависимость

async def require_admin(
    current_user: CurrentUserDep
) -> User:
    '''Проверяем что пользователь является админом'''
    if current_user.role == 'admin':
        return current_user
    else:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="У Вас нет прав !!!")

AdminDep = Annotated[User, Depends(require_admin)]