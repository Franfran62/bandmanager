from uuid import UUID
from datetime import datetime
import re

from pydantic import BaseModel, EmailStr, Field, field_validator

PASSWORD_REGEX = re.compile(r"^(?=.*[A-Z])(?=.*[a-z])(?=.*\d).{8,}$")


class UserRegisterRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, description="Mot de passe de l'utilisateur. Doit contenir au minimum 8 caractères, 1 majuscule, 1 minuscule et 1 chiffre.")
    locale: str = Field(default="fr", description="Locale de l'utilisateur, par exemple 'fr' pour français.")

    @field_validator("password")
    @classmethod
    def password_complexity(cls, value: str) -> str:
        if not PASSWORD_REGEX.match(value):
            raise ValueError(
                "Le mot de passe doit contenir au minimum 8 caractères, "
                "1 majuscule, 1 minuscule et 1 chiffre."
            )
        return value


class UserResponse(BaseModel):
    uuid: UUID
    email: EmailStr
    locale: str
    enable: bool
    verified: bool
    creation_at: datetime

    class Config:
        from_attributes = True
