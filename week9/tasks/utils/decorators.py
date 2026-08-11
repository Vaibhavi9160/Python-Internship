from functools import wraps

from flask_jwt_extended import get_jwt_identity


def admin_required(function):

    @wraps(function)
    def wrapper(*args, **kwargs):

        from tasks.models import User

        user_id = get_jwt_identity()

        user = User.query.get(user_id)

        if not user or user.role != "admin":
            from tasks.utils.responses import error_response

            return error_response(
                "Admin access required",
                403
            )

        return function(*args, **kwargs)

    return wrapper