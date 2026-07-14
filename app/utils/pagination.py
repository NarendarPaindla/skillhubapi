def paginated_response(

    message,

    data,

    page,

    limit,

    total_records,

    total_pages,

    has_next,

    has_previous
):

    return {

        "success":True,

        "message":message,

        "data":data,

        "pagination":{

            "page":page,

            "limit":limit,

            "total_records":total_records,

            "total_pages":total_pages,

            "has_next":has_next,

            "has_previous":has_previous
        }
    }