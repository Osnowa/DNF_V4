from fastapi import APIRouter, HTTPException, status
from sqlalchemy import select

from database.db import SessionDep
from database.models import User
from schemas import SUserRegister, SUserLogin, SUserOut, SToken
from auth.service import hash_password, verify_password, create_access_token

router = APIRouter(
    prefix="/auth",
    tags=["Авторизация"]
)

@router.post("/register", status_code=status.HTTP_201_CREATED, response_model=SUserOut)
async def register(user_data: SUserRegister, session: SessionDep):
    ex = await session.execute(select(User).where(User.email == user_data.email)) # проверяем есть ли такой пользователь
    if ex.scalars().one_or_none():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Пользователь с там email уже существует"
            )

    new_user = User(
        email=user_data.email,
        hashed_password=hash_password(user_data.password) # хешируем пароль
    )

    session.add(new_user)
    await session.commit()
    await session.refresh(new_user) # получаем id после регистрации

    return new_user

@router.post("/login", status_code=status.HTTP_200_OK, response_model=SToken)
async def login(user_data: SUserLogin, session: SessionDep):
    ex = await session.execute(select(User).where(User.email == user_data.email)) # проверяем есть ли такой пользователь
    user = ex.scalars().one_or_none()

    # проверка, есть ли учетка с таким email, и совпадает ли hash пароля
    if not user or not verify_password(user_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Невалидные данные для входа"
        )

    token = create_access_token({"sub": str(user.id)}) # создаем токен, передаем туда id пользователя
    return SToken(access_token=token) 
