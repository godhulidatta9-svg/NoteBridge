import json
import re
import uuid
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.course import Course
from app.models.teacher import Teacher
from app.models.user import User
from app.routes.auth import require_admin
from app.schemas.catalog import (
    CourseCreateRequest,
    CourseResponse,
    CourseUpdateRequest,
    TeacherCreateRequest,
    TeacherResponse,
    TeacherUpdateRequest,
)

router = APIRouter(prefix="/catalog", tags=["Catalog"])

TERM_METADATA = {
    "1-1": ("First", "First", "Year 1, 1st Semester"),
    "1-2": ("First", "Second", "Year 1, 2nd Semester"),
    "2-1": ("Second", "First", "Year 2, 1st Semester"),
    "2-2": ("Second", "Second", "Year 2, 2nd Semester"),
    "3-1": ("Third", "First", "Year 3, 1st Semester"),
    "3-2": ("Third", "Second", "Year 3, 2nd Semester"),
    "4-1": ("Fourth", "First", "Year 4, 1st Semester"),
    "4-2": ("Fourth", "Second", "Year 4, 2nd Semester"),
}


def _slugify(name: str) -> str:
    base = re.sub(r"[^a-z0-9]+", "-", name.strip().lower()).strip("-")
    return base or f"teacher-{uuid.uuid4().hex[:6]}"


def _to_teacher_response(teacher: Teacher) -> TeacherResponse:
    try:
        emails = json.loads(teacher.emails) if teacher.emails else []
    except json.JSONDecodeError:
        emails = [e.strip() for e in (teacher.emails or "").split(",") if e.strip()]
    try:
        mobiles = json.loads(teacher.mobiles) if teacher.mobiles else []
    except json.JSONDecodeError:
        mobiles = [m.strip() for m in (teacher.mobiles or "").split(",") if m.strip()]

    return TeacherResponse(
        id=teacher.id,
        slug=teacher.slug,
        name=teacher.name,
        designation=teacher.designation,
        department=teacher.department,
        is_head=teacher.is_head,
        on_study_leave=teacher.on_study_leave,
        email=emails,
        phone=teacher.phone,
        mobile=mobiles,
    )


# ----------------- Courses (Curriculum) -----------------


@router.get("/courses", response_model=list[CourseResponse])
def list_courses(db: Session = Depends(get_db)):
    return db.query(Course).order_by(Course.term_id.asc(), Course.sn.asc(), Course.id.asc()).all()


@router.post("/courses", response_model=CourseResponse, status_code=status.HTTP_201_CREATED)
def create_course(
    payload: CourseCreateRequest,
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    code = payload.code.strip()
    name = payload.name.strip()
    if not code or not name:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Course code and name are required.")
    if payload.credit < 0:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Credit cannot be negative.")
    if payload.term_id not in TERM_METADATA:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid semester term_id.")

    existing = db.query(Course).filter(Course.code == code).first()
    if existing:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="A course with this code already exists.")

    year, semester, term_label = TERM_METADATA[payload.term_id]
    sn = payload.sn
    if sn is None:
        max_sn = (
            db.query(Course.sn)
            .filter(Course.term_id == payload.term_id)
            .order_by(Course.sn.desc())
            .first()
        )
        sn = (max_sn[0] + 1) if max_sn else 1

    course = Course(
        sn=sn,
        code=code,
        name=name,
        credit=float(payload.credit),
        type=payload.type.strip(),
        pre_requisite=payload.pre_requisite.strip() if payload.pre_requisite else None,
        year=year,
        semester=semester,
        term_id=payload.term_id,
        term_label=term_label,
        resources_count=max(0, int(payload.resources_count)),
        department=payload.department.strip() or "CSE",
    )
    db.add(course)
    db.commit()
    db.refresh(course)
    return course


@router.put("/courses/{course_id}", response_model=CourseResponse)
def update_course(
    course_id: int,
    payload: CourseUpdateRequest,
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course not found.")

    if payload.code is not None:
        cleaned_code = payload.code.strip()
        if not cleaned_code:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Course code cannot be empty.")
        dup = db.query(Course).filter(Course.code == cleaned_code, Course.id != course_id).first()
        if dup:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Another course already uses this code.")
        course.code = cleaned_code

    if payload.name is not None:
        cleaned_name = payload.name.strip()
        if not cleaned_name:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Course name cannot be empty.")
        course.name = cleaned_name

    if payload.credit is not None:
        if payload.credit < 0:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Credit cannot be negative.")
        course.credit = float(payload.credit)

    if payload.type is not None:
        course.type = payload.type.strip()

    if payload.term_id is not None:
        if payload.term_id not in TERM_METADATA:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid semester term_id.")
        year, semester, term_label = TERM_METADATA[payload.term_id]
        course.term_id = payload.term_id
        course.year = year
        course.semester = semester
        course.term_label = term_label

    if payload.pre_requisite is not None:
        course.pre_requisite = payload.pre_requisite.strip() or None
    if payload.sn is not None:
        course.sn = max(1, int(payload.sn))
    if payload.resources_count is not None:
        course.resources_count = max(0, int(payload.resources_count))
    if payload.department is not None:
        course.department = payload.department.strip() or "CSE"

    db.commit()
    db.refresh(course)
    return course


@router.delete("/courses/{course_id}")
def delete_course(
    course_id: int,
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course not found.")
    db.delete(course)
    db.commit()
    return {"detail": "Course deleted successfully", "id": course_id}


# ----------------- Teachers (Faculty) -----------------


@router.get("/teachers", response_model=list[TeacherResponse])
def list_teachers(db: Session = Depends(get_db)):
    teachers = db.query(Teacher).order_by(Teacher.id.asc()).all()
    return [_to_teacher_response(t) for t in teachers]


@router.post("/teachers", response_model=TeacherResponse, status_code=status.HTTP_201_CREATED)
def create_teacher(
    payload: TeacherCreateRequest,
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    name = payload.name.strip()
    designation = payload.designation.strip()
    if not name or not designation:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Teacher name and designation are required.")

    slug = _slugify(name)
    if db.query(Teacher).filter(Teacher.slug == slug).first():
        slug = f"{slug}-{uuid.uuid4().hex[:4]}"

    cleaned_emails = [e.strip() for e in payload.email if e.strip()]
    cleaned_mobiles = [m.strip() for m in payload.mobile if m.strip()]

    teacher = Teacher(
        slug=slug,
        name=name,
        designation=designation,
        department=payload.department.strip() or "CSE",
        is_head=bool(payload.is_head),
        on_study_leave=bool(payload.on_study_leave),
        emails=json.dumps(cleaned_emails),
        phone=payload.phone.strip() if payload.phone else None,
        mobiles=json.dumps(cleaned_mobiles),
    )
    db.add(teacher)
    db.commit()
    db.refresh(teacher)
    return _to_teacher_response(teacher)


@router.put("/teachers/{teacher_id}", response_model=TeacherResponse)
def update_teacher(
    teacher_id: int,
    payload: TeacherUpdateRequest,
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    teacher = db.query(Teacher).filter(Teacher.id == teacher_id).first()
    if not teacher:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Teacher not found.")

    if payload.name is not None:
        cleaned_name = payload.name.strip()
        if not cleaned_name:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Teacher name cannot be empty.")
        teacher.name = cleaned_name
    if payload.designation is not None:
        cleaned_des = payload.designation.strip()
        if not cleaned_des:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Designation cannot be empty.")
        teacher.designation = cleaned_des
    if payload.department is not None:
        teacher.department = payload.department.strip() or "CSE"
    if payload.is_head is not None:
        teacher.is_head = bool(payload.is_head)
    if payload.on_study_leave is not None:
        teacher.on_study_leave = bool(payload.on_study_leave)
    if payload.email is not None:
        teacher.emails = json.dumps([e.strip() for e in payload.email if e.strip()])
    if payload.phone is not None:
        teacher.phone = payload.phone.strip() or None
    if payload.mobile is not None:
        teacher.mobiles = json.dumps([m.strip() for m in payload.mobile if m.strip()])

    db.commit()
    db.refresh(teacher)
    return _to_teacher_response(teacher)


@router.delete("/teachers/{teacher_id}")
def delete_teacher(
    teacher_id: int,
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    teacher = db.query(Teacher).filter(Teacher.id == teacher_id).first()
    if not teacher:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Teacher not found.")
    db.delete(teacher)
    db.commit()
    return {"detail": "Teacher deleted successfully", "id": teacher_id}
