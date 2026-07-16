from bson import ObjectId


def validate_object_id(id: str) -> ObjectId | None:

    if not ObjectId.is_valid(id):
        return None

    return ObjectId(id)