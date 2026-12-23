from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from typing import Annotated
from sqlalchemy.orm import Session
from database import engine
from models import Student
from starlette import status

router = APIRouter()

class StudentRequest(BaseModel):
    firstname: str = Field(min_length=1, max_length=50)
    middlename: str = Field(min_length=1, max_length=50)
    lastname: str = Field(min_length=1, max_length=50)
    matric_number: str = Field(min_length=6, max_length=6)
    department: str = Field(min_length=1, max_length=25)
    hall: str = Field(min_length=1, max_length=25)
    level: int = Field(ge=100, le=999)

def get_db():
    db = Session(engine)

    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]

@router.get("/", status_code=status.HTTP_200_OK)
async def get_all_students(db: db_dependency):
    return db.query(Student).all()

@router.post("/students/", status_code=status.HTTP_201_CREATED)
async def create_student(db: db_dependency, student: StudentRequest):
    new_student = Student(**student.model_dump())
    db.add(new_student)
    db.commit()

@router.get('/firstname/{firstname}', status_code=status.HTTP_200_OK)
async def get_student_by_firstname(db: db_dependency, firstname: str):
    student_model = db.query(Student).filter(Student.firstname.casefold() == firstname.casefold()).first()

    if student_model is not None:
        return student_model
    raise HTTPException(status_code=404, detail="Student does not exist")

@router.get('/matric/{matric}', status_code=status.HTTP_200_OK)
async def get_student_by_matric(db: db_dependency, matric: str):
    student_model = db.query(Student).filter(Student.matric_number.casefold() == matric.casefold()).first()

    if student_model is not None:
        return student_model
    raise HTTPException(status_code=404, detail="Student does not exist")
