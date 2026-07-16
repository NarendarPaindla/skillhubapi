from pydantic import BaseModel
from pydantic import EmailStr
from pydantic import Field


class UserBase(BaseModel):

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


class UserCreate(UserBase):

    password: str = Field(
        ...,
        min_length=8,
        max_length=100
    )


class UserUpdate(UserBase):
    pass


class UserResponse(UserBase):

    id: str