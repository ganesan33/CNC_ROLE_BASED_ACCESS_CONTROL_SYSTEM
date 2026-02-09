from fastapi import HTTPException, status
from app.services.auth import authenticate_user, create_token_for_user
from app.schemas import LoginRequest, TokenResponse


def login(request: LoginRequest) -> TokenResponse:
    user = authenticate_user(request.username, request.password)
    
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password"
        )
    
    token = create_token_for_user(user)
    return TokenResponse(access_token=token)
