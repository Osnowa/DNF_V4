from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from database.db import Base

class User(Base):
    """Данные о пользователе"""
    __tablename__ = 'user'
    id : Mapped[int] = mapped_column(primary_key=True, autoincrement=True, unique=True) # первичный ключ, автоинкремент
    email: Mapped[str] = mapped_column(String(100), unique=True, index=True) # его почта , уникальная
    hashed_password: Mapped[str] = mapped_column(String(200)) # его пароль, захешированный 


class DBWords(Base):
    '''Данные о словах'''
    __tablename__ = 'words'
    id : Mapped[int] = mapped_column(primary_key=True, autoincrement=True, unique=True) # первичный ключ, автоинкремент
    word : Mapped[str]
    word_translate : Mapped[str]
    user_id: Mapped[int] = mapped_column(ForeignKey('user.id'))