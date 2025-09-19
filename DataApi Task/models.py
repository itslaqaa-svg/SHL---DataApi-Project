from sqlmodel import SQLModel, Field, create_engine, Session, select

engine = create_engine("sqlite:///database.db")

class ClassRoom(SQLModel, table=True):
    id: int = Field(primary_key=True, default=None)
    name: str

class ClassInfo(SQLModel):
    name:str

class Student(SQLModel, table=True):
    id: int = Field(primary_key=True, default=None)
    name: str
    age: int
    class_id: int = Field(foreign_key="classroom.id") 

class StudentInfo(SQLModel):
    name: str
    age: int
    class_id: int = Field(foreign_key="classroom.id")     

class Subject(SQLModel, table=True):
    id: int = Field(primary_key=True, default=None)
    name: str
    chapters: int

class SubjectInfo(SQLModel):
    name: str
    chapters: int

class Teacher(SQLModel, table=True):
    id: int = Field(primary_key=True, default=None)
    name: str
    subject_id: int = Field(foreign_key="subject.id")  

class TeacherInfo(SQLModel):
    name: str
    subject_id: int = Field(foreign_key="subject.id")  

class Class_Teacher(SQLModel, table=True):
    class_id: int = Field(foreign_key="classroom.id", primary_key=True)  
    teacher_id: int = Field(foreign_key="teacher.id", primary_key=True)  

class Grades(SQLModel, table=True):
    student_id: int = Field(foreign_key="student.id", primary_key=True)  
    subject_id: int = Field(foreign_key="subject.id", primary_key=True) 




