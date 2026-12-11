from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict


class ResourceResponse(BaseModel):
    id: int
    title: str
    type: str
    course: str
    course_name: str
    teacher: Optional[str] = None
    section: Optional[str] = None
    session: Optional[str] = None
    author: str
    tag: Optional[str] = None
    file_name: str
    file_size: int
    downloads: int
    rating: float
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class ResourceUpdateRequest(BaseModel):
    title: Optional[str] = None
    type: Optional[str] = None
    course: Optional[str] = None
    course_name: Optional[str] = None
    teacher: Optional[str] = None
    section: Optional[str] = None
    session: Optional[str] = None
    author: Optional[str] = None
    tag: Optional[str] = None
    rating: Optional[float] = None
