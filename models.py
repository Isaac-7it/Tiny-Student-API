from database import Base
from sqlalchemy import Column, String,Integer

class Student(Base):
    __tablename__ = "student"

    firstname = Column(String)
    middlename = Column(String)
    lastname = Column(String)
    matric_number = Column(String)
    department = Column(String)
    hall = Column(String)
    level = Column(Integer)