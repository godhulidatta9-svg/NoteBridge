from sqlalchemy import Column, Integer, String, Boolean
from app.database.session import Base


class Teacher(Base):
    __tablename__ = "teachers"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    slug = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, nullable=False)
    designation = Column(String, nullable=False)
    department = Column(String, default="CSE", nullable=False)
    is_head = Column(Boolean, default=False, nullable=False)
    on_study_leave = Column(Boolean, default=False, nullable=False)
    emails = Column(String, default="[]", nullable=False)
    phone = Column(String, nullable=True)
    mobiles = Column(String, default="[]", nullable=False)
