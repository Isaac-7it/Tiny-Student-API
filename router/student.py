from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from typing import Annotated
from sqlalchemy.orm import Session

from database import engine
from models import Student
from starlette import status

router = APIRouter()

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
    db = Session(engine)

    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]

@router.get("/", status_code=status.HTTP_200_OK)
async def get_all_students(db: db_dependency):
    return db.query(Student).all()

@router.get('/{firstname}/')
async def get_student_by_firstname_and_matric(firstname: str, matric: str):
    pass

@router.get('/firstname/{firstname}')
async def get_student_by_firstname(firstname: str):
    pass


@router.get('/matric/{matric}')
async def get_student_by_matric(matric: str):
    pass