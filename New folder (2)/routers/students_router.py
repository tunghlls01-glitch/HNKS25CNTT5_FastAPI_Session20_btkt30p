from fastapi import APIRouter, status, Depends, Request
from schemas import ApiRespone, StudentCreate
from database import handle_connect_DB
from sqlalchemy.orm import Session
from services import get_std_all, add_student

router_student = APIRouter(prefix="/students", tags=["STUDENTS"])

@router_student.get("/", response_model=ApiRespone)
def get_student(request: Request, db: Session = Depends(handle_connect_DB)):
    students = get_std_all(db)

    return {
        "statusCode": status.HTTP_200_OK,
        "message": "Lấy toàn bộ sinh viên thành công",
        "data": students,
        "error": None,
        "path": request.url.path
    }

@router_student.post("/",response_model=ApiRespone,status_code=status.HTTP_201_CREATED)
def create_student(request: Request,new_student: StudentCreate, db: Session = Depends(handle_connect_DB)):
    result = add_student(new_student, db)
    if result == -1:
        return {
            "statusCode": status.HTTP_404_NOT_FOUND,
            "message": "Không tìm thấy lớp học",
            "data": None,
            "error": "khong tim thay lop hoc",
            "path": request.url.path
        }
    if result == -2:
        return {
            "statusCode": status.HTTP_400_BAD_REQUEST,
            "message": "Mã sinh viên đã tồn tại",
            "data": None,
            "error": "sv khong ton tai",
            "path": request.url.path
        }
    return {
        "statusCode": 201,
        "message": "Thêm mới sinh viên thành công!",
        "data": result,
        "error": None,
        "path": request.url.path
    }
