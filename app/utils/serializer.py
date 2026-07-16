def skill_serializer(skill) -> dict:
    user_id = skill.get("user_id")
    return {
        "id": str(skill["_id"]),
        "name": skill["name"],
        "category": skill["category"],
        "level": skill["level"],
        "experience": skill["experience"],
        "user_id": str(user_id) if user_id else None
    }


def skill_serializer_list(skills):
    return [skill_serializer(skill) for skill in skills]


def user_serializer(user) -> dict:
    return {
        "id": str(user["_id"]),
        "full_name": user["full_name"],
        "username": user["username"],
        "email": user["email"],
        "bio": user.get("bio"),
        "location": user.get("location"),
    }


def user_serializer_list(users):
    return [user_serializer(user) for user in users]