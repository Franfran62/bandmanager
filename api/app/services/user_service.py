from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.db.models.user import User
from app.schemas.user import UserRegisterRequest
from app.core.security import hash_password


def register_user(db: Session, data: UserRegisterRequest) -> User:
    user = User(
        email=data.email,
        hash_password=hash_password(data.password),
        locale=data.locale
    )

    db.add(user)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise ValueError("EMAIL_ALREADY_EXISTS")

    db.refresh(user)
    return user
