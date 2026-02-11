from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.schemas.user import UserRegisterRequest, UserResponse
from app.db.deps import get_db
from app.services.user_service import register_user

router = APIRouter(prefix="/auth", tags=["Authentification"])


@router.post(
    "/register",
    summary="Inscription de l'utilisateur",
    description="Crée un nouvel utilisateur avec email + mot de passe (8 caractères minimum, 1 majuscule, 1 minuscule, 1 chiffre).",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
def register(
    payload: UserRegisterRequest,
    db: Session = Depends(get_db),
):
    try:
        user = register_user(db, payload)
        return user
    except ValueError as e:
        if str(e) == "EMAIL_ALREADY_EXISTS":
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already registered",
            )
        raise
