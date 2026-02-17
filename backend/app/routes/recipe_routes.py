from fastapi import APIRouter, Depends, HTTPException
from app.models.recipe_schema import RecipeCreateSchema
from app.middlewares.auth_middleware import get_current_user
from supabase.client import supabase

routes = APIRouter()

# Rota até a receita
@routes.post("/receitas")
async def create_recipe(
    recipe: RecipeCreateSchema,
    user = Depends(get_current_user)
):
    
    user_id = user.user.id  # Obtendo o ID do usuário autenticado

    data = supabase.table("receitas").insert({
        "titulo": recipe.titulo,
        "descricao": recipe.descricao,
        "ingredientes": recipe.ingredientes,
        "usuario_id": user_id
    }).execute()

# Retorna a receita criada
@routes.get("/receitas")
async def list_recipes():
    
    data = supabase.table("receitas").select("*").execute()

    return data.data

# Deletar receita
@router.delete("/receitas/{receita_id}")
async def delete_recipe(
    receita_id: str,
    user = Depends(get_current_user)
):

    user_id = user.user.id

    recipe = supabase.table("receitas") \
        .select("*") \
        .eq("id", receita_id) \
        .single() \
        .execute()

    if recipe.data["usuario_id"] != user_id:
        raise HTTPException(status_code=403, detail="Sem permissão")

    supabase.table("receitas") \
        .delete() \
        .eq("id", receita_id) \
        .execute()

    return {"message": "Receita deletada"}