# Neste schema vai tudo que é generico, ou seja, tudo que é comum entre os outros schemas.

from pydantic import BaseModel

class BaseResponse(BaseModel):
    """Resposta base para todos os schemas de resposta, garantindo que todos tenham um campo de sucesso e uma mensagem."""
    message: str

class TokenResponse(BaseResponse):
    """Resposta para o schema de token, garantindo que ele tenha um campo de token além dos campos da resposta base."""
    access_token: str
    token_type: str = "bearer"

class RefreshTokenResponse(BaseResponse):
    refresh_token: str