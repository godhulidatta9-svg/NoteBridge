from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.course import Course
from app.models.resource import Resource
from app.models.teacher import Teacher
from app.models.user import User
from app.routes.auth import require_admin
from app.routes.resources import UPLOAD_DIR
from app.schemas.user import UserResponse, UserUpdateRequest
from app.services.auth_service import to_user_response

router = APIRouter(prefix="/admin", tags=["Admin"], dependencies=[Depends(require_admin)])


class AdminStatsResponse(BaseModel):
    total_resources: int
    total_users: int
    total_downloads: int
    total_storage_bytes: int
    total_courses: int
    total_teachers: int
    upload_dir: str


@router.get("/stats", response_model=AdminStatsResponse)
def get_admin_stats(db: Session = Depends(get_db)):
    total_resources = db.query(func.count(Resource.id)).scalar() or 0
    total_users = db.query(func.count(User.id)).scalar() or 0
    total_downloads = db.query(func.coalesce(func.sum(Resource.downloads), 0)).scalar() or 0
    total_storage_bytes = db.query(func.coalesce(func.sum(Resource.file_size), 0)).scalar() or 0
    total_courses = db.query(func.count(Course.id)).scalar() or 0
    total_teachers = db.query(func.count(Teacher.id)).scalar() or 0

    return AdminStatsResponse(
        total_resources=int(total_resources),
        total_users=int(total_users),
        total_downloads=int(total_downloads),
        total_storage_bytes=int(total_storage_bytes),
        total_courses=int(total_courses),
        total_teachers=int(total_teachers),
        upload_dir=UPLOAD_DIR,
    )


@router.get("/users", response_model=list[UserResponse])
def list_users(db: Session = Depends(get_db)):
    users = db.query(User).order_by(User.id.asc()).all()
    return [to_user_response(u) for u in users]


@router.put("/users/{user_id}", response_model=UserResponse)
def update_user(
    user_id: int,
    payload: UserUpdateRequest,
    db: Session = Depends(get_db),
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    if payload.full_name is not None:
        user.full_name = payload.full_name.strip() or None
    if payload.department is not None:
        user.department = payload.department.strip() or None

    db.commit()
    db.refresh(user)
    return to_user_response(user)
