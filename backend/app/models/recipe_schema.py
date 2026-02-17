# Criando schema para o modelo de receitas
from pydantic import BaseModel

class RecipeCreateSchema(BaseModel):
    title: str
    description: str | None = None
    ingredients: str
    instructions: str

# Criando resposta de receita
class RecipeResponseSchema(BaseModel):
    id: int
    title: str
    description: str
    ingredients: str
    instructions: str

class UpdateRecipeSchema(BaseModel):
    title: str | None = None
    description: str | None = None
    ingredients: str | None = None
    instructions: str | None = None

class RecipeListResponseSchema(BaseModel):
    recipes: list[RecipeResponseSchema]

class RecipeDeleteSchema(BaseModel):
    id: int