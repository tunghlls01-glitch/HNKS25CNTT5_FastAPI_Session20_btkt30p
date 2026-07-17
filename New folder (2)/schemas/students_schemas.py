from pydantic import BaseModel, ConfigDict, Field
from typing import Any, Optional
class StudentCreate(BaseModel):
    student_code: str = Field(..., min_length=3, max_length=20)
    full_name: str = Field(..., min_length=2, max_length=100)
    email: str = Field(..., min_length=1)
    class_id: int = Field(..., ge=1)
    
class ClassRespone(BaseModel):
    id: int
    class_code: str
    class_name: str

    model_config = ConfigDict(from_attributes=True)

class DataRespone(BaseModel):
    id: int
    student_code: str
    full_name: str
    email: str
    classroom: ClassRespone | None

    model_config = ConfigDict(from_attributes=True)

class ApiRespone(BaseModel):
    statusCode: int
    message: str
    data: Optional[Any] = None
    error: Optional[str] = None
    path: str