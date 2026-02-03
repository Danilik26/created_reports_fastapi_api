import hashlib

from datetime import datetime, timezone
from jose import jwt
from passlib.context import CryptContext

from server_generetad_reports.core import settings

pwd_context = CryptContext(schemes = ["bcrypt"], deprecated = "auto")

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hash_password: str) -> bool:
    return pwd_context.verify(plain_password, hash_password)

def generate_token(self, data: dict, expires_delta: datetime | None = None) -> str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + expires_delta
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, settings.JWT_SEKRET_KEY, algorithm = [settings.JWT_ALGORITM])

def decode_token(token) -> dict:
    return jwt.decode(token, settings.JWT_SEKRET_KEY, algorithms = [settings.JWT_ALGORITM])

def get_token_hash(row_token: str) -> str:
    return hashlib.sha256(row_token.encode()).hexdigest()

def verify_token_hash(token: str, token_hash: str) -> bool:
    return  get_token_hash(token) == token_hash