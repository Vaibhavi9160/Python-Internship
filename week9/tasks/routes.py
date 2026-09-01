from datetime import datetime

from flask import Blueprint, request

from flask_jwt_extended import (
    create_access_token,
    create_refresh_token,
    get_jwt_identity,
    jwt_required
)

from tasks.models import db, User, Task, Comment

from tasks.schemas import (
    validate_registration,
    validate_login,
    validate_task_data
)

from tasks.utils.responses import (
    success_response,
    error_response
)

from tasks import limiter


api = Blueprint("api", __name__)


# ==========================================================
# BASIC API
# ==========================================================

@api.route("/", methods=["GET"])
def home():

    return success_response(
        {
            "name": "Task Management REST API",
            "version": "1.0"
        },
        "API is running"
    )


# ==========================================================
# AUTHENTICATION
# ==========================================================

@api.route("/auth/register", methods=["POST"])
@limiter.limit("5 per minute")
def register():

    data = request.get_json()

    validation = validate_registration(data)

    if not validation["valid"]:
        return error_response(
            "Validation failed",
            400,
            validation["errors"]
        )

    if User.query.filter_by(
        username=data["username"]
    ).first():

        return error_response(
            "Username already exists",
            409
        )

    if User.query.filter_by(
        email=data["email"]
    ).first():

        return error_response(
            "Email already exists",
            409
        )

    user = User(
        username=data["username"],
        email=data["email"]
    )

    user.set_password(data["password"])

    db.session.add(user)

    db.session.commit()

    access_token = create_access_token(
        identity=user.id
    )

    refresh_token = create_refresh_token(
        identity=user.id
    )

    return success_response(
        {
            "user": user.to_dict(),
            "access_token": access_token,
            "refresh_token": refresh_token
        },
        "User registered successfully",
        201
    )


@api.route("/auth/login", methods=["POST"])
@limiter.limit("10 per minute")
def login():

    data = request.get_json()

    validation = validate_login(data)

    if not validation["valid"]:
        return error_response(
            "Validation failed",
            400,
            validation["errors"]
        )

    user = User.query.filter_by(
        email=data["email"]
    ).first()

    if not user or not user.check_password(
        data["password"]
    ):

        return error_response(
            "Invalid email or password",
            401
        )

    access_token = create_access_token(
    identity=str(user.id)
)
    refresh_token = create_refresh_token(
    identity=str(user.id)
)
    return success_response(
        {
            "user": user.to_dict(),
            "access_token": access_token,
            "refresh_token": refresh_token
        },
        "Login successful"
    )


@api.route("/auth/refresh", methods=["POST"])
@jwt_required(refresh=True)
def refresh():

    user_id = get_jwt_identity()

    access_token = create_access_token(
        identity=user_id
    )

    return success_response(
        {
            "access_token": access_token
        },
        "Access token refreshed"
    )


# ==========================================================
# USERS
# ==========================================================

@api.route("/users", methods=["GET"])
@jwt_required()
def get_users():

    users = User.query.all()

    return success_response(
        {
            "users": [
                user.to_dict()
                for user in users
            ]
        }
    )


@api.route("/users/<int:user_id>", methods=["GET"])
@jwt_required()
def get_user(user_id):

    user = User.query.get(user_id)

    if not user:
        return error_response(
            "User not found",
            404
        )

    return success_response(
        {
            "user": user.to_dict()
        }
    )


@api.route("/users/<int:user_id>", methods=["PUT"])
@jwt_required()
def update_user(user_id):

    current_user_id = get_jwt_identity()

    if current_user_id != user_id:
        return error_response(
            "You can only update your own account",
            403
        )

    user = User.query.get(user_id)

    if not user:
        return error_response(
            "User not found",
            404
        )

    data = request.get_json()

    if "username" in data:
        user.username = data["username"]

    if "email" in data:
        user.email = data["email"]

    if "password" in data:
        user.set_password(data["password"])

    db.session.commit()

    return success_response(
        {
            "user": user.to_dict()
        },
        "User updated successfully"
    )


@api.route("/users/<int:user_id>", methods=["DELETE"])
@jwt_required()
def delete_user(user_id):

    current_user_id = get_jwt_identity()

    if current_user_id != user_id:
        return error_response(
            "You can only delete your own account",
            403
        )

    user = User.query.get(user_id)

    if not user:
        return error_response(
            "User not found",
            404
        )

    db.session.delete(user)

    db.session.commit()

    return success_response(
        message="User deleted successfully",
        status_code=204
    )


# ==========================================================
# TASK LIST + CREATE
# ==========================================================

@api.route("/tasks", methods=["GET"])
@jwt_required()
def get_tasks():

    current_user_id = get_jwt_identity()

    page = request.args.get(
        "page",
        1,
        type=int
    )

    per_page = request.args.get(
        "per_page",
        10,
        type=int
    )

    status = request.args.get("status")

    priority = request.args.get("priority")

    category = request.args.get("category")

    search = request.args.get("search")

    sort_by = request.args.get(
        "sort_by",
        "created_at"
    )

    sort_order = request.args.get(
        "sort_order",
        "desc"
    )

    query = Task.query.filter(
        (Task.user_id == current_user_id)
        |
        (Task.assigned_to_id == current_user_id)
    )

    if status:
        query = query.filter(
            Task.status == status
        )

    if priority:
        query = query.filter(
            Task.priority == priority
        )

    if category:
        query = query.filter(
            Task.category == category
        )

    if search:

        query = query.filter(
            (Task.title.ilike(f"%{search}%"))
            |
            (Task.description.ilike(f"%{search}%"))
        )

    allowed_sort_fields = {
        "created_at": Task.created_at,
        "updated_at": Task.updated_at,
        "due_date": Task.due_date,
        "priority": Task.priority,
        "title": Task.title
    }

    column = allowed_sort_fields.get(
        sort_by,
        Task.created_at
    )

    if sort_order == "asc":
        query = query.order_by(column.asc())
    else:
        query = query.order_by(column.desc())

    pagination = query.paginate(
        page=page,
        per_page=per_page,
        error_out=False
    )

    return success_response(
        {
            "tasks": [
                task.to_dict()
                for task in pagination.items
            ],
            "pagination": {
                "page": pagination.page,
                "per_page": pagination.per_page,
                "total_pages": pagination.pages,
                "total_items": pagination.total,
                "has_next": pagination.has_next,
                "has_prev": pagination.has_prev
            }
        }
    )


@api.route("/tasks", methods=["POST"])
@jwt_required()
def create_task():

    current_user_id = get_jwt_identity()

    data = request.get_json()

    validation = validate_task_data(data)

    if not validation["valid"]:
        return error_response(
            "Validation failed",
            400,
            validation["errors"]
        )

    due_date = None

    if data.get("due_date"):

        due_date = datetime.strptime(
            data["due_date"],
            "%Y-%m-%d"
        ).date()

    task = Task(
        title=data["title"],
        description=data.get(
            "description",
            ""
        ),
        status=data.get(
            "status",
            "pending"
        ),
        priority=data.get(
            "priority",
            "medium"
        ),
        category=data.get(
            "category",
            "general"
        ),
        due_date=due_date,
        user_id=current_user_id
    )

    db.session.add(task)

    db.session.commit()

    return success_response(
        {
            "task": task.to_dict()
        },
        "Task created successfully",
        201
    )


# ==========================================================
# SINGLE TASK
# ==========================================================

@api.route("/tasks/<int:task_id>", methods=["GET"])
@jwt_required()
def get_task(task_id):

    current_user_id = get_jwt_identity()

    task = Task.query.filter(
        Task.id == task_id,
        (
            (Task.user_id == current_user_id)
            |
            (Task.assigned_to_id == current_user_id)
        )
    ).first()

    if not task:
        return error_response(
            "Task not found",
            404
        )

    return success_response(
        {
            "task": task.to_dict()
        }
    )


@api.route("/tasks/<int:task_id>", methods=["PUT", "PATCH"])
@jwt_required()
def update_task(task_id):

    current_user_id = int(get_jwt_identity())

    task = Task.query.filter_by(
        id=task_id,
        user_id=current_user_id
    ).first()

    if not task:
        return error_response(
            "Task not found",
            404
        )

    data = request.get_json()

    if not data:
        return error_response(
            "Request body is required",
            400
        )

    # Update only the fields that were provided
    if "title" in data:
        task.title = data["title"]

    if "description" in data:
        task.description = data["description"]

    if "status" in data:
        task.status = data["status"]

    if "priority" in data:
        task.priority = data["priority"]

    if "category" in data:
        task.category = data["category"]

    if "due_date" in data:

        if data["due_date"]:
            try:
                task.due_date = datetime.strptime(
                    data["due_date"],
                    "%Y-%m-%d"
                ).date()

            except ValueError:
                return error_response(
                    "Due date must be in YYYY-MM-DD format",
                    400
                )

        else:
            task.due_date = None

    db.session.commit()

    # Refresh the object from the database
    db.session.refresh(task)

    return success_response(
        {
            "task": task.to_dict()
        },
        "Task updated successfully"
    )


@api.route("/tasks/<int:task_id>", methods=["DELETE"])
@jwt_required()
def delete_task(task_id):

    current_user_id = get_jwt_identity()

    task = Task.query.filter_by(
        id=task_id,
        user_id=current_user_id
    ).first()

    if not task:
        return error_response(
            "Task not found",
            404
        )

    db.session.delete(task)

    db.session.commit()

    return success_response(
        message="Task deleted successfully",
        status_code=204
    )


# ==========================================================
# TASK ASSIGNMENT
# ==========================================================

@api.route(
    "/tasks/<int:task_id>/assign",
    methods=["POST"]
)
@jwt_required()
def assign_task(task_id):

    current_user_id = get_jwt_identity()

    task = Task.query.filter_by(
        id=task_id,
        user_id=current_user_id
    ).first()

    if not task:
        return error_response(
            "Task not found",
            404
        )

    data = request.get_json()

    assigned_to_id = data.get(
        "assigned_to_id"
    )

    if not assigned_to_id:
        return error_response(
            "assigned_to_id is required",
            400
        )

    user = User.query.get(
        assigned_to_id
    )

    if not user:
        return error_response(
            "Assigned user not found",
            404
        )

    task.assigned_to_id = assigned_to_id

    db.session.commit()

    return success_response(
        {
            "task": task.to_dict()
        },
        "Task assigned successfully"
    )


# ==========================================================
# COMMENTS
# ==========================================================

@api.route(
    "/tasks/<int:task_id>/comments",
    methods=["POST"]
)
@jwt_required()
def add_comment(task_id):

    current_user_id = get_jwt_identity()

    task = Task.query.filter(
        Task.id == task_id,
        (
            (Task.user_id == current_user_id)
            |
            (Task.assigned_to_id == current_user_id)
        )
    ).first()

    if not task:
        return error_response(
            "Task not found",
            404
        )

    data = request.get_json()

    content = data.get("content")

    if not content:
        return error_response(
            "Comment content is required",
            400
        )

    comment = Comment(
        content=content,
        task_id=task_id,
        user_id=current_user_id
    )

    db.session.add(comment)

    db.session.commit()

    return success_response(
        {
            "comment": comment.to_dict()
        },
        "Comment added successfully",
        201
    )


@api.route(
    "/tasks/<int:task_id>/comments",
    methods=["GET"]
)
@jwt_required()
def get_comments(task_id):

    current_user_id = get_jwt_identity()

    task = Task.query.filter(
        Task.id == task_id,
        (
            (Task.user_id == current_user_id)
            |
            (Task.assigned_to_id == current_user_id)
        )
    ).first()

    if not task:
        return error_response(
            "Task not found",
            404
        )

    comments = Comment.query.filter_by(
        task_id=task_id
    ).order_by(
        Comment.created_at.asc()
    ).all()

    return success_response(
        {
            "comments": [
                comment.to_dict()
                for comment in comments
            ]
        }
    )