from typing import Optional
from pydantic import BaseModel, ConfigDict


class CourseResponse(BaseModel):
    id: int
    sn: int
    code: str
    name: str
    credit: float
    type: str
    pre_requisite: Optional[str] = None
    year: str
    semester: str
    term_id: str
    term_label: str
    resources_count: int
    department: str

    model_config = ConfigDict(from_attributes=True)


class CourseCreateRequest(BaseModel):
    code: str
    name: str
    credit: float
    type: str = "Theory"
    term_id: str = "1-1"
    pre_requisite: Optional[str] = None
    sn: Optional[int] = None
    resources_count: int = 0
    department: str = "CSE"


class CourseUpdateRequest(BaseModel):
    code: Optional[str] = None
    name: Optional[str] = None
    credit: Optional[float] = None
    type: Optional[str] = None
    term_id: Optional[str] = None
    pre_requisite: Optional[str] = None
    sn: Optional[int] = None
    resources_count: Optional[int] = None
    department: Optional[str] = None


class TeacherResponse(BaseModel):
    id: int
    slug: str
    name: str
    designation: str
    department: str
    is_head: bool
    on_study_leave: bool
    email: list[str]
    phone: Optional[str] = None
    mobile: list[str]


class TeacherCreateRequest(BaseModel):
    name: str
    designation: str = "Lecturer"
    department: str = "CSE"
    is_head: bool = False
    on_study_leave: bool = False
    email: list[str] = []
    phone: Optional[str] = None
    mobile: list[str] = []


class TeacherUpdateRequest(BaseModel):
    name: Optional[str] = None
    designation: Optional[str] = None
    department: Optional[str] = None
    is_head: Optional[bool] = None
    on_study_leave: Optional[bool] = None
    email: Optional[list[str]] = None
    phone: Optional[str] = None
    mobile: Optional[list[str]] = None
