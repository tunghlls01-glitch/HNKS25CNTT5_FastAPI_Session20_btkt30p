from sqlalchemy.orm import Session,joinedload
from models.students import StudentsModel
from models.classrooms import ClassroomsModel
from schemas import StudentCreate
def get_std_all(db: Session):
    return db.query(StudentsModel).options(joinedload(StudentsModel.classroom)).all()


def add_student(new_student: StudentCreate, db: Session):
    classroom = db.query(ClassroomsModel).filter(ClassroomsModel.id == new_student.class_id).first()
    if classroom is None:
        return -1
    student = db.query(StudentsModel).filter(StudentsModel.student_code == new_student.student_code).first()
    if student:
        return -2
    obj = StudentsModel(
        student_code=new_student.student_code,
        full_name=new_student.full_name,
        email=new_student.email,
        class_id=new_student.class_id
    )

    db.add(obj)
    db.commit()
    db.refresh(obj)

    return obj