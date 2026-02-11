from datetime import timedelta
from jose import jwt
from redis.asyncio import Redis
from pydantic import ValidationError

from server_generetad_reports.core.security import hash_password, verify_password
from server_generetad_reports.core.security import generate_token, decode_token, get_token_hash, verify_token_hash
from server_generetad_reports.core.config_data import settings
from server_generetad_reports.core.exceptions import UserAlreadyExistsException

from server_generetad_reports.pydantic_shemas.shemas_for_auth.schemas_jwt import JWTTokenDataSchema, JWTTokenPayloadSchema
from server_generetad_reports.pydantic_shemas.shemas_for_auth.schemas_user import  UserResponseSchema, UserCreateSchema, AuthUserResponsSchems

from server_generetad_reports.worck_db.unit_of_work.unit_of_work_db import IUnitOfWorkBase



class AuthService:

    def __init__(self, uow: IUnitOfWorkBase, redis: Redis):
        self.uow = uow
        self.redis = redis
        self.secret_key = settings.JWT_SEKRET_KEY
        self.algorithm = settings.JWT_ALGORITM
        
    async def register_new_user(self, user_data: UserCreateSchema) -> UserResponseSchema:
        async with self.uow:
            user_by_name = await self.uow.user_repository.get_user_by_username(user_data.username)
            if user_by_name:
                raise UserAlreadyExistsException(user_data.username)
            
            hashed_pwd = hash_password(user_data.password)

            user_dict = user_data.model_dump()
            user_dict["hashed_password"] = hashed_pwd
            del user_dict["password"]

            new_user = await self.uow.user_repository.create(user_dict)
            return UserResponseSchema.model_validate(new_user)
        
    async def auth_user(self, username: str, password: str) -> AuthUserResponsSchems | None:
        async with self.uow:
            user = await self.uow.user_repository.get_user_by_username(username)
            if not user or not verify_password(password, user.hashed_password):
                return None
            
            tokens = await self._create_tokens(user_id = user.id)

            return AuthUserResponsSchems(
                user = UserResponseSchema.model_validate(user),
                jwt_tokens = tokens
            )
        
    async def refresh_tokens(self, refresh_token: str) -> JWTTokenDataSchema:
        try:
            payload_data = decode_token(refresh_token)
            payload = JWTTokenPayloadSchema(**payload_data)
        except (jwt.PyJWTError, ValidationError):
            raise ValueError("Invalid token")
        
        if not payload.sub:
            raise ValueError("Invalid token payload")

        stored_token_hash = self.redis.get(f"refresh:{payload.sub}")
        if not verify_token_hash(refresh_token, stored_token_hash):
            raise ValueError("Token expired or blacklisted")
        
        return await self._create_tokens(payload.sub)

        
    async def logout(self, user_id: str):
        key = f"refresh:{user_id}"
        await self.redis.delete(key)
        return True
        
    async def _create_tokens(self, user_id: str) -> JWTTokenDataSchema:
        access_token = generate_token(
            data = {"sub": str(user_id), "type":"access"},
            expires_delta = timedelta(settings.JWT_ACCESS_TOKEN_EXP_MINUTE)
        )
        refresh_token = generate_token(
            data = {"sub": str(user_id), "type":"refresh"},
            expires_delta = timedelta(settings.JWT_REFRESH_TOKEN_EXP_DAY)
        )

        await self.redis.set(
            f"refresh:{user_id}",
            get_token_hash(refresh_token),
            ex = timedelta(settings.JWT_REFRESH_TOKEN_EXP_DAY)
        )

        return JWTTokenDataSchema(
            access_token = access_token,
            refresh_token = refresh_token
        )
