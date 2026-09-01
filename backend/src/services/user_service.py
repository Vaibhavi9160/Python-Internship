from sqlalchemy.orm import Session

from ..models.user import User
from ..schemas import UserCreate, UserUpdate
from ..utils.auth import hash_password, verify_password


class UserService:
    """Service for user-related database operations."""

    @staticmethod
    def create_user(db: Session, user_create: UserCreate) -> User:
        """Create a new user with hashed password."""
        hashed_password = hash_password(user_create.password)
        
        db_user = User(
            name=user_create.name,
            email=user_create.email,
            password=hashed_password,
        )
        
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        
        return db_user

    @staticmethod
    def get_user_by_id(db: Session, user_id: int) -> User | None:
        """Get a user by ID."""
        return db.query(User).filter(User.id == user_id).first()

    @staticmethod
    def get_user_by_email(db: Session, email: str) -> User | None:
        """Get a user by email."""
        return db.query(User).filter(User.email == email).first()

    @staticmethod
    def get_all_users(db: Session, skip: int = 0, limit: int = 100) -> list[User]:
        """Get all users with pagination."""
        return db.query(User).offset(skip).limit(limit).all()

    @staticmethod
    def update_user(
        db: Session,
        user_id: int,
        user_update: UserUpdate
    ) -> User | None:
        """Update a user's information."""
        db_user = UserService.get_user_by_id(db, user_id)
        
        if not db_user:
            return None
        
        if user_update.name is not None:
            db_user.name = user_update.name
        
        if user_update.email is not None:
            db_user.email = user_update.email
        
        db.commit()
        db.refresh(db_user)
        
        return db_user

    @staticmethod
    def delete_user(db: Session, user_id: int) -> bool:
        """Delete a user."""
        db_user = UserService.get_user_by_id(db, user_id)
        
        if not db_user:
            return False
        
        db.delete(db_user)
        db.commit()
        
        return True

    @staticmethod
    def authenticate_user(
        db: Session,
        email: str,
        password: str
    ) -> User | None:
        """Authenticate a user by email and password."""
        user = UserService.get_user_by_email(db, email)
        
        if not user:
            return None
        
        if not verify_password(password, user.password):
            return None
        
        return user
