from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    full_name: str = Field(
        ...,
        min_length=2,
        max_length=100
    )

    username: str = Field(
        ...,
        min_length=3,
        max_length=30
    )

    email: EmailStr

    bio: str | None = None

    location: str | None = None


class UserUpdate(BaseModel):
    full_name: str = Field(
        ...,
        min_length=2,
        max_length=100
    )

    username: str = Field(
        ...,
        min_length=3,
        max_length=30
    )

    email: EmailStr

    bio: str | None = None

    location: str | None = None


class UserResponse(BaseModel):
    id: str

    full_name: str

    username: str

    email: EmailStr

    bio: str | None = None

    location: str | None = None