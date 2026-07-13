from pydantic import BaseModel,Field

class SkillCreate(BaseModel):
    name: str=Field(...,min_length=2,max_length=50)
    category: str=Field(...,min_length=2)
    level:str=Field(...)
    experience:int=Field(...,ge=0)

class SkillResponse(BaseModel):
    id:str
    name:str
    category:str
    experience:int

class SkillUpdate(BaseModel):
    name:str=Field(...,min_length=2)
    category:str
    level:str
    experience:int = Field(...,ge=0)