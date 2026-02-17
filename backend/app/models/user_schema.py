# Tudo que é relacionado a usuários, como criação, resposta, etc, vai ficar aqui.

from pydantic import BaseModel, EmailStr, Field, field_validator, model_validator

# Essa classe é para validar os dados de criação de um usuário, garantindo que o nome tenha um tamanho mínimo e máximo, e que o email seja válido.
class UserCreateSchema(BaseModel):
    name: str = Field(min_length=2, max_length=150)
    email: EmailStr
    password: str = Field(min_length=6, max_length=128)
    confirm_password: str = Field(min_length=6, max_length=128)

# Atualiza os dados do usuário, como nome e email, garantindo que o nome tenha um tamanho mínimo e máximo, e que o email seja válido.
class UpdateUserSchema(BaseModel):
    name: str = Field(min_length=2, max_length=150) 
    email: EmailStr

# Essa classe é para validar a senha, garantindo que ela tenha um tamanho mínimo e máximo.
class PasswordSchema(BaseModel):
    password: str = Field(min_length=6, max_length=128)

# ---------------------------------------------
#   VALIDAÇÕES GERAIS PARA USUÁRIOS
# --------------------------------------------- 

# Validação da senha
class FieldValidatorPassword(PasswordSchema):
    @field_validator('password')
    def validate_password(cls, value):
        if not any(char.isdigit() for char in value):
            raise ValueError('A senha deve conter pelo menos um número.')
        if not any(char.isalpha() for char in value):
            raise ValueError('A senha deve conter pelo menos uma letra.')
        return value

# Validação da senha com confirmação
class ValidatePasswordSchema(PasswordSchema):
    confirm_password: str = Field(min_length=6, max_length=128)

    @model_validator(mode="self")
    def passwords_match(cls, values):
        password = values.get('password')
        confirm_password = values.get('confirm_password')
        if password != confirm_password:
            raise ValueError('As senhas não coincidem.')
        return values