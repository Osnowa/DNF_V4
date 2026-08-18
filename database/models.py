from sqlalchemy import ForeignKey, String, Enum as SQLAlchemyEnum
from sqlalchemy.orm import Mapped, mapped_column
from enum import Enum, StrEnum

from database.db import Base

class Role(StrEnum):
    '''Роли пользователей'''
    user = 'user'
    admin = 'admin'


class User(Base):
    """Данные о пользователе"""
    __tablename__ = 'user'
    id : Mapped[int] = mapped_column(primary_key=True, autoincrement=True, unique=True) # первичный ключ, автоинкремент
    email: Mapped[str] = mapped_column(String(100), unique=True, index=True) # его почта , уникальная
    hashed_password: Mapped[str] = mapped_column(String(200)) # его пароль, захешированный 
    role: Mapped[Role] = mapped_column(SQLAlchemyEnum(Role), nullable=False, default=Role.user)


class DBWords(Base):
    '''Данные о словах'''
    __tablename__ = 'words'
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, unique=True) # первичный ключ, автоинкремент
    word: Mapped[str]
    word_translate: Mapped[str]
    user_id: Mapped[int] = mapped_column(ForeignKey('user.id', ondelete="CASCADE")) # связка с пользователями, 
                                                    # удаление связанных слов при удалении пользователя

