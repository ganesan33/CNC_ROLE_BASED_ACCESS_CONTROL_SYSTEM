from fastapi import APIRouter
from app.controllers.auth import login
from app.schemas import LoginRequest, TokenResponse

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/login", response_model=TokenResponse)
def login_route(request: LoginRequest):
    return login(request)
