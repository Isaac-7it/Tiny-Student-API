from fastapi import FastAPI
from pydantic import BaseModel
from typing import Annotated

from sqlalchemy.orm import Session
from database import Base, engine
import models

models.Base.metadata.create_all(bind=engine)

class StudentRequest(BaseModel):
    pass
app = FastAPI()

STUDENTS = [
    {
        'firstname': 'Isaac',
        'middlename': 'Oluwamayowa',
        'lastname': 'Aladegbehingbe',
        'matric_number': '243563',
        'department': 'Mathematics',
        'hall': 'Independence Hall',
        'level': 300
    },
    {
        'firstname': 'David',
        'middlename': 'Oluwaseun',
        'lastname': 'Adeyemi',
        'matric_number': '243564',
        'department': 'Computer Science',
        'hall': 'Tedder Hall',
        'level': '200'
    },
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

@app.get('/{firstname}/')
async def get_student_by_firstname_and_matric(firstname: str, matric: str):
    filtered_students = []

    for student in STUDENTS:
        if student['firstname'].casefold() == firstname.casefold() and student['matric_number'].casefold() == matric.casefold():
            filtered_students.append(student)

    if not filtered_students:
        return {
            'message': 'Student not Found!'
        }
    return filtered_students

@app.get('/firstname/{firstname}')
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


@app.get('/matric/{matric}')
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