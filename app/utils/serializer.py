def skill_serializer(skill)->dict:
    return{
        "id":str(skill["_id"]),
        "name":skill["name"],
        "category":skill["category"],  
        "experience":skill["experience"]
    }

def skill_serializer_list(skills):
    return [skill_serializer(skill) for skill in skills]
