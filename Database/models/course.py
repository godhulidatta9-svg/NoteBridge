from sqlalchemy import Column, Integer, String, Float
from app.database.session import Base


class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    sn = Column(Integer, default=1, nullable=False)
    code = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, nullable=False)
    credit = Column(Float, nullable=False)
    type = Column(String, nullable=False)
    pre_requisite = Column(String, nullable=True)
    year = Column(String, nullable=False)
    semester = Column(String, nullable=False)
    term_id = Column(String, index=True, nullable=False)
    term_label = Column(String, nullable=False)
    resources_count = Column(Integer, default=0, nullable=False)
    department = Column(String, default="CSE", nullable=False)
