from database import Base
from sqlalchemy import Column, String,Integer

class Student(Base):
    __tablename__ = "student"
    id = Column(Integer, primary_key=True)
    firstname = Column(String)
    middlename = Column(String)
    lastname = Column(String)
    matric_number = Column(String, primary_key=True)
    department = Column(String)
    hall = Column(String)
    level = Column(Integer)