from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, Float, DateTime
from app.database.session import Base


class Resource(Base):
    __tablename__ = "resources"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String, nullable=False)
    type = Column(String, nullable=False)
    course = Column(String, index=True, nullable=False)
    course_name = Column(String, nullable=False)
    teacher = Column(String, nullable=True)
    section = Column(String, nullable=True)
    session = Column(String, nullable=True)
    author = Column(String, nullable=False)
    tag = Column(String, nullable=True)
    file_name = Column(String, nullable=False)
    stored_file_name = Column(String, nullable=False)
    file_size = Column(Integer, nullable=False)
    downloads = Column(Integer, default=0, nullable=False)
    rating = Column(Float, default=5.0, nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
