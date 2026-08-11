from datetime import datetime


VALID_STATUSES = [
    "pending",
    "in_progress",
    "completed"
]

VALID_PRIORITIES = [
    "low",
    "medium",
    "high"
]


def validate_registration(data):

    errors = {}

    if not data:
        return {
            "valid": False,
            "errors": {
                "body": ["Request body is required"]
            }
        }

    username = data.get("username")
    email = data.get("email")
    password = data.get("password")

    if not username:
        errors["username"] = [
            "Username is required"
        ]
    elif len(username) < 3:
        errors["username"] = [
            "Username must be at least 3 characters"
        ]

    if not email:
        errors["email"] = [
            "Email is required"
        ]
    elif "@" not in email:
        errors["email"] = [
            "Invalid email address"
        ]

    if not password:
        errors["password"] = [
            "Password is required"
        ]
    elif len(password) < 6:
        errors["password"] = [
            "Password must be at least 6 characters"
        ]

    return {
        "valid": len(errors) == 0,
        "errors": errors
    }


def validate_login(data):

    errors = {}

    if not data:
        errors["body"] = [
            "Request body is required"
        ]
        return {
            "valid": False,
            "errors": errors
        }

    if not data.get("email"):
        errors["email"] = [
            "Email is required"
        ]

    if not data.get("password"):
        errors["password"] = [
            "Password is required"
        ]

    return {
        "valid": len(errors) == 0,
        "errors": errors
    }


def validate_task_data(data, update=False):

    errors = {}

    if not data:
        return {
            "valid": False,
            "errors": {
                "body": ["Request body is required"]
            }
        }

    if not update and not data.get("title"):
        errors["title"] = [
            "Title is required"
        ]

    if "title" in data:

        if not isinstance(data["title"], str):
            errors["title"] = [
                "Title must be a string"
            ]

        elif len(data["title"].strip()) < 3:
            errors["title"] = [
                "Title must be at least 3 characters"
            ]

    if "status" in data:

        if data["status"] not in VALID_STATUSES:
            errors["status"] = [
                "Status must be one of: "
                + ", ".join(VALID_STATUSES)
            ]

    if "priority" in data:

        if data["priority"] not in VALID_PRIORITIES:
            errors["priority"] = [
                "Priority must be one of: "
                + ", ".join(VALID_PRIORITIES)
            ]

    if "due_date" in data and data["due_date"]:

        try:
            datetime.strptime(
                data["due_date"],
                "%Y-%m-%d"
            )

        except ValueError:

            errors["due_date"] = [
                "Due date must be in YYYY-MM-DD format"
            ]

    return {
        "valid": len(errors) == 0,
        "errors": errors
    }