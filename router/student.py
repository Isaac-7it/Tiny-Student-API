from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from typing import Annotated
from sqlalchemy.orm import Session
from models import Student
from starlette import status

router = APIRouter

class StudentRequest(BaseModel):
    id: int = Field(gt=0)
    firstname: str = Field(min_length=1, max_length=50)
    middlename: str = Field(min_length=1, max_length=50)
    lastname: str = Field(min_length=1, max_length=50)
    matric_number: str = Field(min_length=6, max_length=3)
    department: str = Field(min_length=1, max_length=25)
    hall: str = Field(min_length=1, max_length=25)
    level: int = Field(max_length=3, min_length=3)

def get_db():
    db = Session()

    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]

@router.get("/", status_code=status.HTTP_200_OK)
async def get_all_students(db: db_dependency):
    db.query(Student).all()

@router.get('/{firstname}/')
async def get_student_by_firstname_and_matric(firstname: str, matric: str):
    pass

@router.get('/firstname/{firstname}')
async def get_student_by_firstname(firstname: str):
    filtered_students = []

    for student in STUDENTS:
        if student['firstname'].casefold() == firstname.casefold():
            filtered_students.append(student)

    if not filtered_students:
        return {
            'message': 'Student not Found!'
        }
    return filtered_students


@router.get('/matric/{matric}')
async def get_student_by_matric(matric: str):
    filtered_students = []

    for student in STUDENTS:
        if student['matric_number'].casefold() == matric.casefold():
            filtered_students.append(student)

    if not filtered_students:
        return {
            'message': 'Student not Found!'
        }

    return filtered_students