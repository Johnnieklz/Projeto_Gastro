from fastapi import APIRouter
from app.models.auth_schemas import RegisterSchema, LoginSchema, AuthResponse
from app.services.user_service import register_user, login_user

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register", response_model=AuthResponse)
def register(data: RegisterSchema):
    return register_user(data)


@router.post("/login", response_model=AuthResponse)
def login(data: LoginSchema):
    return login_user(data)