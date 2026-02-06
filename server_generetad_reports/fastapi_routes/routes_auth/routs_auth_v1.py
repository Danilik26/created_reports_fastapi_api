from fastapi import APIRouter, Depends, HTTPException, status
from redis.asyncio import Redis

from server_generetad_reports.pydantic_shemas.shemas_for_auth import UserCreateSchema, UserLoginSchema, AuthUserResponsSchems, JWTTokenDataSchema
from server_generetad_reports.services.auth import AuthService
from server_generetad_reports.worck_db import DBUnitOfWorck
from server_generetad_reports.core import get_redis



router = APIRouter("/api/v1/auth", tags = ["Auth"])


async def get_auth_services(
    redis: Redis = Depends(get_redis)
) -> AuthService:
    return AuthService(uow = DBUnitOfWorck(), redis = redis)


@router.post("/register", response_model = AuthUserResponsSchems)
async def register_user(
    user_data: UserCreateSchema,
    service: AuthService = Depends(get_auth_services)
):
    try:
        user = await service.register_new_user(user_data)
        return await service.auth_user(user_data.username, user_data.password)
    except ValueError as e:
        return HTTPException(status_code = 400, detail = str(e))

@router.post("/login", response_model = AuthUserResponsSchems)
async def login(
    data: UserLoginSchema,
    service: AuthService = Depends(get_auth_services)
):
    result = await service.auth_user(data.username, data.password)
    if not result:
        return HTTPException(status_code = 401, detail = "invalid userbaner or password")
    return result

@router.post("/refrash", response_model = JWTTokenDataSchema)
async def refresh(
    refresh_token: str,
    service: AuthService = Depends(get_auth_services)
):
    try:
        return await service.refresh_tokens(refresh_token)
    except ValueError as e:
        return HTTPException(status_code = 401, detail = str(e))
    
@router.post("/logout")
async def logout(
    refresh_token: str,
    service: AuthService = Depends(get_auth_services)
):
    result = await service.logout()
    if not result:
        return HTTPException(status_code = 401, detail = "token is not defended")
    return result