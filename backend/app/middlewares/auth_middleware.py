# Neste middleware vai tudo que é relacionado à autenticação, ou seja, tudo que é comum entre os middlewares de login e registro.
# auth middleware para verificar o token de autenticação e obter o usuário atual
from fastapi import Header, HTTPException
from app.services.auth.service import supabase

async def get_current_user(authorization: str = Header(...)):
    
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Token inválido")

    token = authorization.split(" ")[1]

    user = supabase.auth.get_user(token)

    if not user:
        raise HTTPException(status_code=401, detail="Usuário não autenticado")

    return user
