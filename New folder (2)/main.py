from fastapi import FastAPI 
from database import Base , engine
import models
from routers.students_router import router_student
Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(router_student)

@app.get("/")
def home():
    return {"message" : "Dữ liệu thành công"}