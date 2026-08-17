from pydantic import BaseModel, ConfigDict, EmailStr

class BaseWord(BaseModel):
    word: str
    word_translate: str

class WordAdd(BaseWord):
    '''Схема для получения от пользователя'''
    pass

class WordGet(BaseWord):
    '''То что отдаем пользователю'''
    id: int
    model_config = ConfigDict(from_attributes=True) # теперь мы сможем преобразовать sqlAlchemy в pydantic

class Update_Word(BaseModel):
    word: str | None = None
    word_translate: str | None = None
    model_config = ConfigDict(from_attributes=True)

### === Для авторизации и регистрации ===

class SUserRegister(BaseModel):
    email: EmailStr
    password: str

class SUserLogin(BaseModel):
    email: EmailStr
    password: str

# Ответ — без пароля!
class SUserOut(BaseModel):
    id: int
    email: str
    model_config = {"from_attributes": True}  # работает с ORM-объектами

class SToken(BaseModel):
    access_token: str
    token_type: str = "bearer"