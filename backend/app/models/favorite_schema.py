# Criando o schema para o modelo de favoritos
from pydantic import BaseModel

class FavoriteCreateSchema(BaseModel):
    user_id: int
    recipe_id: int

class FavoriteResponseSchema(BaseModel):
    id: int
    user_id: int
    recipe_id: int

class FavoriteListResponseSchema(BaseModel):
    favorites: list[FavoriteResponseSchema]

class FavoriteDeleteSchema(BaseModel):
    id: int

class FavoriteUpdateSchema(BaseModel):
    user_id: int | None = None
    recipe_id: int | None = None