import re
from sqlalchemy import func
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.user import User
from app.schemas.user import UserRegisterRequest, UserLoginRequest, UserResponse, NWU_EMAIL_REGEX, NWU_ERROR_MESSAGE
from app.core.config import settings
from app.core.security import hash_password, verify_password


def is_admin_email(email: str) -> bool:
    return bool(email and email.strip().lower() == settings.ADMIN_EMAIL.strip().lower())


def to_user_response(user: User) -> UserResponse:
    return UserResponse(
        id=user.id,
        email=user.email,
        full_name=user.full_name,
        department=user.department,
        is_admin=is_admin_email(user.email),
    )


def ensure_admin_user(db: Session) -> User:
    admin_email = settings.ADMIN_EMAIL.strip().lower()
    admin_user = db.query(User).filter(User.email == admin_email).first()
    if not admin_user:
        admin_user = User(
            email=admin_email,
            hashed_password=hash_password(settings.ADMIN_PASSWORD),
            full_name="NoteBridge Admin",
            department="Administration",
        )
        db.add(admin_user)
        db.commit()
        db.refresh(admin_user)
    elif not verify_password(settings.ADMIN_PASSWORD, admin_user.hashed_password):
        admin_user.hashed_password = hash_password(settings.ADMIN_PASSWORD)
        if not admin_user.full_name:
            admin_user.full_name = "NoteBridge Admin"
        db.commit()
        db.refresh(admin_user)
    return admin_user


def register_user(db: Session, request: UserRegisterRequest) -> User:
    email = request.email
    # Enforce strict NWU regex validation on service level
    if not email or not re.match(NWU_EMAIL_REGEX, email):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=NWU_ERROR_MESSAGE
        )

    if is_admin_email(email):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="This account is reserved for the system administrator."
        )

    # Check for existing user
    existing_user = db.query(User).filter(User.email == email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="An account with this email address already exists."
        )

    # Hash password securely with bcrypt
    hashed_pwd = hash_password(request.password)
    user = User(
        email=email,
        hashed_password=hashed_pwd,
        full_name=request.full_name or f"Student {email.split('@')[0]}",
        department=request.department or "Computer Science & Engineering (CSE)"
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def authenticate_user(db: Session, request: UserLoginRequest) -> User:
    email = request.email.strip().lower()
    user = db.query(User).filter(func.lower(User.email) == email).first()
    if not user or not verify_password(request.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password."
        )
    if request.department and request.department.strip() and not is_admin_email(user.email):
        user.department = request.department.strip()
        db.commit()
        db.refresh(user)
    return user
