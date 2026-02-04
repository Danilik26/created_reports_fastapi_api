from pydantic import BaseModel


class JWTTokenDataSchema(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class JWTTokenPayloadSchema(BaseModel):
    sub: str | None = None
    exp: int | None = None
    type: str | None = None