# Rota para o favorito

from fastapi import APIRouter, Depends
from ..supabase.client import supabase
from app.middlewares.auth_middleware import get_current_user

routes = APIRouter()

@routes.post("/favorites/{receita_Id}")
async def favorite_recipe(
    receita_id: str,
    user = Depends(get_current_user)
):
    
    user_id = user.user.id

    data = supabase.table("favoritos").insert({
        "usuario_id": user_id,
        "receita_id": receita_id
    }).execute()

    return {"message": "Receita favoritada"}

# Listar favorito 

@routes.get("/favorites")
async def list_favorites(user = Depends(get_current_user)):
    user_id = user.user.id

    data = supabase.table("favoritos") \
        .select("*, receitas(*)") \
        .eq("usuario_id", user_id) \
        .execute()

    return data
