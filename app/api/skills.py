from fastapi import APIRouter,status,HTTPException
from typing import List
from app.db.database import database
from bson import ObjectId
from app.schemas.skill_schema import SkillCreate, SkillResponse,SkillUpdate
from app.utils.serializer import (skill_serializer_list,skill_serializer)
from app.utils.object_id import validate_object_id

router=APIRouter(prefix="/skills",tags=["Skills"])


@router.post("/",status_code=status.HTTP_201_CREATED)
async def create_skill(skill: SkillCreate):
    result= await database.skills.insert_one(skill.model_dump())
    return {
        "message":"skill created successfully",
        "skill_id":str(result.inserted_id),
        "name":skill.name
    }

@router.get(
    "/",
    response_model=List[SkillResponse]
)
async def get_skills():
    skills = await database.skills.find().to_list(length=None)
    return skill_serializer_list(skills)



@router.get("/{skill_id}",response_model=SkillResponse)
async def get_skills(skill_id:str):
    object_id=validate_object_id(skill_id)
    skill=await database.skills.find_one(
        {
            "_id":object_id,
        }
    )
    if skill is None:
        raise HTTPException(
            status_code=404,
            detail="Skill Not Found"
        )
    return skill_serializer(skill)

@router.put("/{skill_id}",response_model=SkillResponse)
async def update_skill(skill_id:str,skill:SkillUpdate):
    object_id=validate_object_id(skill_id)
    result=await database.skills.update_one(
        {"_id":object_id},
        {"$set":skill.model_dump()}

    )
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
    result=await database.skills.delete_one(
        {
            "_id":object_id,
        }
    )
    if result.deleted_count==0:
        raise HTTPException(
            status_code=404,
            detail="Skill Not Found"
        )
    return { "message":"deleted successfully"}