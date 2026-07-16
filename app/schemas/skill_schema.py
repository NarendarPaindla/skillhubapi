from pydantic import BaseModel
from pydantic import Field


class SkillBase(BaseModel):
    name: str = Field(
        ...,
        min_length=2,
        max_length=100,
        description="Skill name"
    )

    category: str = Field(
        ...,
        min_length=2,
        max_length=50,
        description="Skill category"
    )

    level: str = Field(
        ...,
        min_length=2,
        max_length=30,
        description="Skill level"
    )

    experience: int = Field(
        ...,
        ge=0,
        le=50,
        description="Years of experience"
    )


class SkillCreate(SkillBase):
    pass


class SkillUpdate(SkillBase):
    pass


class SkillResponse(SkillBase):
    id: str
    user_id: str