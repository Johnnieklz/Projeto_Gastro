# Neste schema vai tudo que é relacionado à autenticação, ou seja, tudo que é comum entre os schemas de login e registro.

from .base_schemas import BaseResponse
from pydantic import BaseModel, EmailStr, Field

class RegisterSchema(BaseModel):
    name: str = Field(min_length=2, max_length=150)
    email: EmailStr
    password: str = Field(min_length=6, max_length=128)

class LoginSchema(BaseModel):
    email: EmailStr
    password: str = Field(min_length=6, max_length=128)

class ForgotPasswordSchema(BaseModel):
    email: EmailStr

class ResetPasswordSchema(BaseModel):
    token: str
    new_password: str = Field(min_length=6, max_length=128)

# Essa classe é para reenviar o token.
class RefreshTokenSchema(BaseModel):
    refresh_token: str

# Essa classe é para validar a resposta da autenticação, garantindo que ela tenha um campo de token além dos campos da resposta base.
class AuthResponse(BaseResponse):
    access_token: str
    token_type: str = "bearer"

