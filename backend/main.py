from fastapi import FastAPI
from app.routes.health import router as health_router
from app.routes.favorite_routes import routes as favorite_router
from app.routes.recipe_routes import routes as recipe_router
from app.routes.auth_routes import router as auth_router


app = FastAPI()

app.include_router(health_router)
app.include_router(auth_router)
app.include_router(favorite_router)
app.include_router(recipe_router)


@app.get("/")
def root():
    return {"Hello": "World"}