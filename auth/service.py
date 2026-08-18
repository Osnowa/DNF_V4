from datetime import datetime, timedelta, timezone
from jose import JWTError, jwt
import bcrypt
from environs import Env

env = Env()
env.read_env()

SECRET_KEY = env.str('SECRET_KEY')
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30  # время жизни токена

def hash_password(password: str) -> str:
    '''Хэширование пароля'''
    # encode = из строки в байты; genslat = генерация соли; decode = из байтов в строку
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

def verify_password(password: str, hashed_password: str) -> bool:
    '''Проверка пароля'''
    # encode = наш пароль из строки в байты; после хешируем эту строку и сравниваем при помощи checkpw
    return bcrypt.checkpw(password.encode(), hashed_password.encode())



# === JWT токен - создаем токен ===

def create_access_token(data:dict) -> str:
    '''Создаем токен'''
    # data is payload, в нем хранится служебная информация, обычно id и время жизни токена 
    to_encode = data.copy() # копия, что бы не менять оригинал
    
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES) # время жизни токена в минутах
    to_encode["exp"] = expire

    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

def decode_access_token(token: str) -> dict | None:
    '''Декодирование токена -> Расшифровка токена, возвращает словарь с данными payload'''
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM]) # если токен не валидный или истек, вернет None
    except JWTError:
        return None