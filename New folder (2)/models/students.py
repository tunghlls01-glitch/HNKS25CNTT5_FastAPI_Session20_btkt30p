from database import Base
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

class StudentsModel(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    student_code = Column(String(100), nullable=False)
    full_name = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False)

    class_id = Column(Integer, ForeignKey("classrooms.id"))

    classroom = relationship(
        "ClassroomsModel",
        back_populates="students"
    )