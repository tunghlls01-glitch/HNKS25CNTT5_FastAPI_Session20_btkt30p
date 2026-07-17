from database import Base
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

class ClassroomsModel(Base):
    __tablename__ = "classrooms"

    id = Column(Integer, primary_key=True, index=True)
    class_code = Column(String(100), nullable=False)
    class_name = Column(String(100), nullable=False)

    students = relationship(
        "StudentsModel",
        back_populates="classroom"
    )