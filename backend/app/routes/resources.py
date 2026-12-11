import os
import re
import uuid
from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile, status
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from app.core.config import BASE_DIR
from app.database.session import get_db
from app.models.resource import Resource
from app.models.user import User
from app.routes.auth import require_admin
from app.schemas.resource import ResourceResponse, ResourceUpdateRequest

router = APIRouter(prefix="/resources", tags=["Resources"])

UPLOAD_DIR = os.path.join(BASE_DIR, "uploads")
MAX_FILE_SIZE_BYTES = 20 * 1024 * 1024  # 20 MB
ALLOWED_EXTENSIONS = {".pdf", ".ppt", ".pptx", ".doc", ".docx"}


def _sanitize_filename(filename: str) -> str:
    base = os.path.basename(filename or "resource")
    return re.sub(r"[^A-Za-z0-9._-]", "_", base)


@router.get("", response_model=list[ResourceResponse])
def list_resources(db: Session = Depends(get_db)):
    return db.query(Resource).order_by(Resource.created_at.desc()).all()


@router.post("/upload", response_model=ResourceResponse, status_code=status.HTTP_201_CREATED)
def upload_resource(
    title: str = Form(...),
    type: str = Form(...),
    course: str = Form(...),
    course_name: str = Form(...),
    author: str = Form(...),
    teacher: str = Form(None),
    section: str = Form(None),
    session: str = Form(None),
    tag: str = Form(None),
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    original_name = os.path.basename(file.filename or "")
    _, ext = os.path.splitext(original_name.lower())
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Unsupported file type. Allowed: PDF, PPT, PPTX, DOC, DOCX.",
        )

    os.makedirs(UPLOAD_DIR, exist_ok=True)
    safe_name = _sanitize_filename(original_name)
    stored_name = f"{uuid.uuid4().hex[:12]}_{safe_name}"
    dest_path = os.path.join(UPLOAD_DIR, stored_name)

    total_bytes = 0
    try:
        with open(dest_path, "wb") as buffer:
            while chunk := file.file.read(1024 * 1024):
                total_bytes += len(chunk)
                if total_bytes > MAX_FILE_SIZE_BYTES:
                    raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail="File size exceeds the 20 MB limit.",
                    )
                buffer.write(chunk)
    except HTTPException:
        if os.path.exists(dest_path):
            os.remove(dest_path)
        raise
    finally:
        file.file.close()

    if total_bytes == 0:
        if os.path.exists(dest_path):
            os.remove(dest_path)
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Uploaded file is empty.",
        )

    resource = Resource(
        title=title.strip(),
        type=type.strip(),
        course=course.strip(),
        course_name=course_name.strip(),
        teacher=teacher.strip() if teacher else None,
        section=section.strip() if section else None,
        session=session.strip() if session else None,
        author=author.strip(),
        tag=tag.strip() if tag else None,
        file_name=original_name,
        stored_file_name=stored_name,
        file_size=total_bytes,
    )
    db.add(resource)
    db.commit()
    db.refresh(resource)
    return resource


@router.get("/{resource_id}/download")
def download_resource(resource_id: int, db: Session = Depends(get_db)):
    resource = db.query(Resource).filter(Resource.id == resource_id).first()
    if not resource:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Resource not found")

    file_path = os.path.join(UPLOAD_DIR, resource.stored_file_name)
    if not os.path.isfile(file_path):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Stored file not found on server")

    resource.downloads += 1
    db.commit()

    return FileResponse(
        path=file_path,
        filename=resource.file_name,
        media_type="application/octet-stream",
    )


@router.put("/{resource_id}", response_model=ResourceResponse)
def update_resource(
    resource_id: int,
    payload: ResourceUpdateRequest,
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    resource = db.query(Resource).filter(Resource.id == resource_id).first()
    if not resource:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Resource not found")

    if payload.title is not None:
        cleaned_title = payload.title.strip()
        if not cleaned_title:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Title cannot be empty")
        resource.title = cleaned_title
    if payload.type is not None:
        resource.type = payload.type.strip()
    if payload.course is not None:
        resource.course = payload.course.strip()
    if payload.course_name is not None:
        resource.course_name = payload.course_name.strip()
    if payload.teacher is not None:
        resource.teacher = payload.teacher.strip() or None
    if payload.section is not None:
        resource.section = payload.section.strip() or None
    if payload.session is not None:
        resource.session = payload.session.strip() or None
    if payload.author is not None:
        cleaned_author = payload.author.strip()
        if not cleaned_author:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Author cannot be empty")
        resource.author = cleaned_author
    if payload.tag is not None:
        resource.tag = payload.tag.strip() or None
    if payload.rating is not None:
        if payload.rating < 0 or payload.rating > 5:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Rating must be between 0 and 5")
        resource.rating = round(float(payload.rating), 1)

    db.commit()
    db.refresh(resource)
    return resource


@router.delete("/{resource_id}")
def delete_resource(
    resource_id: int,
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    resource = db.query(Resource).filter(Resource.id == resource_id).first()
    if not resource:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Resource not found")

    file_path = os.path.join(UPLOAD_DIR, resource.stored_file_name)
    if os.path.isfile(file_path):
        os.remove(file_path)

    db.delete(resource)
    db.commit()
    return {"detail": "Resource deleted successfully", "id": resource_id}
