from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from typing import Annotated
from sqlalchemy.orm import Session
from database import engine
from models import Student
from starlette import status

STUDENTS = [
    {
        'firstname': 'Grace',
        'middlename': 'Oluwatoyin',
        'lastname': 'Okafor',
        'matric_number': '243565',
        'department': 'Statistics',
        'hall': 'Queen Idia Hall',
        'level': '300'
    },
    {
        'firstname': 'Samuel',
        'middlename': 'Ayomide',
        'lastname': 'Bello',
        'matric_number': '243566',
        'department': 'Mathematics',
        'hall': 'Kuti Hall',
        'level': '100'
    },
    {
        'firstname': 'Esther',
        'middlename': 'Temiloluwa',
        'lastname': 'Adebayo',
        'matric_number': '243567',
        'department': 'Physics',
        'hall': 'Queen Elizabeth II Hall',
        'level': '400'
    },
    {
        'firstname': 'Daniel',
        'middlename': 'Oluwadamilare',
        'lastname': 'Ogunleye',
        'matric_number': '243568',
        'department': 'Computer Science',
        'hall': 'Sultan Bello Hall',
        'level': '300'
    },
    {
        'firstname': 'Faith',
        'middlename': 'Chiamaka',
        'lastname': 'Nwosu',
        'matric_number': '243569',
        'department': 'Chemistry',
        'hall': 'Mellanby Hall',
        'level': '200'
    },
    {
        'firstname': 'Michael',
        'middlename': 'Emmanuel',
        'lastname': 'Olawale',
        'matric_number': '243570',
        'department': 'Mathematics',
        'hall': 'Independence Hall',
        'level': '400'
    },
    {
        'firstname': 'Deborah',
        'middlename': 'Abisola',
        'lastname': 'Williams',
        'matric_number': '243571',
        'department': 'Statistics',
        'hall': 'Queen Idia Hall',
        'level': '100'
    },
    {
        'firstname': 'Peter',
        'middlename': 'Oluwatobi',
        'lastname': 'Eze',
        'matric_number': '243572',
        'department': 'Physics',
        'hall': 'Tedder Hall',
        'level': '300'
    },
    {
        'firstname': 'David',
        'middlename': 'Oluwatobi',
        'lastname': 'Okafor',
        'matric_number': '243575',
        'department': 'Mathematics',
        'hall': 'Independence Hall',
        'level': '300'
    },
    {
        'firstname': 'David',
        'middlename': 'Emmanuel',
        'lastname': 'Bello',
        'matric_number': '243576',
        'department': 'Physics',
        'hall': 'Kuti Hall',
        'level': '100'
    },
    {
        'firstname': 'Grace',
        'middlename': 'Oluwatoyin',
        'lastname': 'Adeyemi',
        'matric_number': '243577',
        'department': 'Statistics',
        'hall': 'Queen Idia Hall',
        'level': '300'
    },
    {
        'firstname': 'Grace',
        'middlename': 'Chiamaka',
        'lastname': 'Nwosu',
        'matric_number': '243578',
        'department': 'Chemistry',
        'hall': 'Mellanby Hall',
        'level': '200'
    }
]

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
    '''Establishes db connection'''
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

@router.get('/firstname/{firstname}')
async def get_student_by_firstname(firstname: str):
    pass


@router.get('/matric/{matric}')
async def get_student_by_matric(matric: str):
    pass