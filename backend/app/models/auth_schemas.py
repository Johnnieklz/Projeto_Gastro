# Neste schema vai tudo que é relacionado à autenticação, ou seja, tudo que é comum entre os schemas de login e registro.
from supabase.client import supabase
from app.models.auth_schemas import RegisterSchema, LoginSchema, AuthResponse
from fastapi import HTTPException


def register_user(data: RegisterSchema) -> AuthResponse:
    try:
        # 1. Criar usuário no Supabase Auth
        response = supabase.auth.sign_up({
            "email": data.email,
            "password": data.password
        })

        # 2. Verificar se deu erro
        if not response.user:
            raise HTTPException(status_code=400, detail="Erro ao criar usuário")

        user_id = response.user.id

        # 3. Inserir na tabela usuarios
        insert_response = supabase.table("usuarios").insert({
            "id": user_id,
            "nome": data.nome
        }).execute()

        if insert_response.data is None:
            raise HTTPException(status_code=400, detail="Erro ao salvar dados do usuário")

        # 4. Pegar token (se existir)
        access_token = None
        if response.session:
            access_token = response.session.access_token

        return AuthResponse(
            message="Usuário criado com sucesso",
            access_token=access_token,
            token_type="bearer"
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


def login_user(data: LoginSchema) -> AuthResponse:
    try:
        # 1. Login no Supabase
        response = supabase.auth.sign_in_with_password({
            "email": data.email,
            "password": data.password
        })

        if not response.user or not response.session:
            raise HTTPException(status_code=401, detail="Email ou senha inválidos")

        user_id = response.user.id
        access_token = response.session.access_token

        # 2. Buscar nome na tabela usuarios
        user_data = supabase.table("usuarios").select("nome").eq("id", user_id).execute()

        nome = None
        if user_data.data:
            nome = user_data.data[0]["nome"]

        return AuthResponse(
            message="Login realizado com sucesso",
            access_token=access_token,
            token_type="bearer"
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))











"""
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

"""