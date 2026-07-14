from fastapi import APIRouter,status,HTTPException,Query
from typing import Annotated
from app.db.database import database
from app.schemas.skill_schema import SkillCreate, SkillResponse,SkillUpdate
from app.utils.serializer import (skill_serializer_list,skill_serializer)
from app.utils.object_id import validate_object_id
from app.services.skill_service import skill_service
from app.utils.pagination import paginated_response
router=APIRouter(prefix="/skills",tags=["Skills"])


@router.post("/",status_code=status.HTTP_201_CREATED)
async def create_skill(skill: SkillCreate):
    result= await skill_service.create_skill(skill)
    return {
        "message":"skill created successfully",
        "skill_id":str(result.inserted_id),
        "name":skill.name
    }

@router.get("/")
async def get_skills(page:Annotated[int,Query(ge=1)]=1,limit:Annotated[int,Query(ge=1,le=100)]=10):
    result = await skill_service.get_all_skills(page,limit)
    return paginated_response(  message="Skills fetched successfully",

    data=skill_serializer_list(
        result["skills"]
    ),

    page=result["page"],

    limit=result["limit"],

    total_records=result["total_records"],

    total_pages=result["total_pages"],

    has_next=result["has_next"],

    has_previous=result["has_previous"]
)



@router.get("/{skill_id}",response_model=SkillResponse)
async def get_skills(skill_id:str):
    object_id=validate_object_id(skill_id)
    skill= await skill_service.get_skill(object_id)
    if skill is None:
        raise HTTPException(
            status_code=404,
            detail="Skill Not Found"
        )
    return skill_serializer(skill)

@router.put("/{skill_id}",response_model=SkillResponse)
async def update_skill(skill_id:str,skill:SkillUpdate):
    object_id=validate_object_id(skill_id)
    result=await skill_service.update_skill(object_id, skill)
    if result.matched_count==0:
        raise HTTPException(
            status_code=404,
            detail="Skill not Found"
        )
    update_skill=await database.skills.find_one(
        {"_id":object_id}
    )
    return skill_serializer(update_skill)

@router.delete("/{skill_id}")
async def delete_skill(skill_id:str):
    object_id=validate_object_id(skill_id)
    result=await skill_service.delete_skill(object_id)
    if result.deleted_count==0:
        raise HTTPException(
            status_code=404,
            detail="Skill Not Found"
        )
    return { "message":"deleted successfully"}

