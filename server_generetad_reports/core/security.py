from hashlib import sha256
from datetime import datetime, timezone
from jose import jwt, JWTError
from passlib.context import CryptContext
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession

from server_generetad_reports.core import settings
from server_generetad_reports.core import get_session
from server_generetad_reports.worck_db import DBUnitOfWorck, IUnitOfWorkBase
from server_generetad_reports.worck_db.models.model_user import UserModel


pwd_context = CryptContext(schemes = ["bcrypt"], deprecated = "auto")
oauth2_sheme = OAuth2PasswordBearer(tokenUrl = "/api/v1/auth/login")


def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hash_password: str) -> bool:
    return pwd_context.verify(plain_password, hash_password)

def generate_token(data: dict, expires_delta: datetime | None = None) -> str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + expires_delta
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, settings.JWT_SEKRET_KEY, algorithms = [settings.JWT_ALGORITM])

def decode_token(token) -> dict:
    try:
        return jwt.decode(token, settings.JWT_SEKRET_KEY, algorithms = [settings.JWT_ALGORITM])
    except JWTError as e:
        print(f"Error JWT, message: {e}")
        return

def get_token_hash(row_token: str) -> str:
    return sha256(row_token.encode()).hexdigest()

def verify_token_hash(token: str, token_hash: str) -> bool:
    return  get_token_hash(token) == token_hash

async def get_current_user(
    token: str = Depends(oauth2_sheme),
    uow: IUnitOfWorkBase = Depends(DBUnitOfWorck),
) -> UserModel:
    credenteils_exception = HTTPException(
        status_code = status.HTTP_401_UNAUTHORIZED,
        detail = "Could not validate credeteils",
        headers = {"WWW-Authenticate":"Bearer"}
    )
    
    payload = decode_token(token)
    if payload is None:
        raise credenteils_exception
    
    user_id = payload.get("sub")
    if not user_id:
        raise credenteils_exception
    
    async with uow:
        user = await uow.user_repository.get(int(user_id))
        if user is None:
            raise credenteils_exception
        return user