from uuid import UUID
from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime

from server_generetad_reports.pydantic_shemas.shemas_for_auth.schemas_jwt import JWTTokenDataSchema

class UserBaseSchema(BaseModel):
    username: str


class UserCreateSchema(UserBaseSchema):
    password: str = Field(min_length = 8, description = "password has been 8 and more characters")


class UserLoginSchema(UserBaseSchema):
    password: str


class UserResponseSchema(UserBaseSchema):
    id: UUID
    is_active: bool
    creted_at: datetime

    model_config = ConfigDict(from_attributes=True)


class AuthUserResponsSchems(BaseModel):
    user: UserResponseSchema
    jwt_tokens: JWTTokenDataSchema