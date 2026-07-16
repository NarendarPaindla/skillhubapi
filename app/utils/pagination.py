def paginated_response(
    message: str,
    data,
    page: int,
    limit: int,
    total_records: int,
    total_pages: int,
    has_next: bool,
    has_previous: bool
):

    return {

        "success": True,

        "message": message,

        "data": data,

        "pagination": {

            "page": page,

            "limit": limit,

            "total_records": total_records,

            "total_pages": total_pages,

            "has_next": has_next,

            "has_previous": has_previous,

            "current_count": len(data)
        }
    }