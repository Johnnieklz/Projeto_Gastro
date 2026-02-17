from fastapi import FastAPI
from app.routes.health import router as health_router
from app.routes.favorite_routes import routes as favorite_routes
from app.routes.recipe_routes import routes as recipe_routes


app = FastAPI()
app.include_router(health_router)
app.include_router(favorite_routes)
app.include_router(recipe_routes)

@app.get("/")
def root():
    return {"Hello": "World"}
