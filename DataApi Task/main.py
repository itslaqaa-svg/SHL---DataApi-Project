from fastapi import FastAPI
from sqlmodel import Session
from data import engine, create_data
from models import *

create_data()

app = FastAPI()

# adding informations to the data 
@app.post("/add class")
def add_class(class_room : ClassInfo):
    with Session(engine) as session:
        obj = ClassRoom(**class_room.model_dump())
        session.add(obj)
        session.commit()
        session.refresh(obj)
        return obj
     
@app.post("/add student")
def add_student(student : StudentInfo):
    with Session(engine) as session:
        obj = Student(**student.model_dump())
        session.add(obj)
        session.commit()
        session.refresh(obj)
        return obj
    
@app.post("/add subject")
def add_subject(subject : SubjectInfo):
    with Session(engine) as session:
        obj = Subject(**subject.model_dump())
        session.add(obj)
        session.commit()
        session.refresh(obj)
        return obj
    
@app.post("/add teacher")
def add_subject(teacher : TeacherInfo):
    with Session(engine) as session:
        obj = Teacher(**teacher.model_dump())
        session.add(obj)
        session.commit()
        session.refresh(obj)
        return obj

# Show the stored information

# showing all classes
@app.get("/classes")
def get_all_classes():
    with Session(engine) as session:
        obj = session.exec(select(ClassRoom)).all()
        return obj
    
# showing class by its id  
@app.get("/class/{id}")
def get_class(id:int):
    with Session(engine) as session:
        obj = session.exec(select(ClassRoom).where(ClassRoom.id == id)).one_or_none()
        return obj

# showing all students 
@app.get("/students")
def get_all_students():
    with Session(engine) as session:
        obj = session.exec(select(Student)).all()
        return obj

# showing student by its id   
@app.get("/student/{id}")
def get_student(id:int):
    with Session(engine) as session:
        obj = session.exec(select(Student).where(Student.id == id)).one_or_none()
        return obj

# showing all the students in one class by class id  
@app.get("/class/{classroom_id}/students")
def get_students_by_class(classroom_id:int):
    with Session(engine) as session:
        obj = session.exec(select(Student).where(Student.class_id == classroom_id)).all()
        return obj   

# showing all subjects
@app.get("/subjects")
def get_all_subjects():
    with Session(engine) as session:
        obj = session.exec(select(Subject)).all()
        return obj

# showing subject by its id    
@app.get("/subject/{id}")
def get_subject(id:int):
    with Session(engine) as session:
        obj = session.exec(select(Subject).where(Subject.id == id)).one_or_none()
        return obj

# showing all teachers
@app.get("/teachers")
def get_all_teachers():
    with Session(engine) as session:
        obj = session.exec(select(Teacher)).all()
        return obj

# showing teacher by its id   
@app.get("/teacher/{id}")
def get_teacher(id:int):
    with Session(engine) as session:
        obj = session.exec(select(Teacher).where(Teacher.id == id)).one_or_none()
        return obj

# showing teacher with the subject
@app.get("/teachers/{id}/subject")
def get_subject_teachers(id: int):
    with Session(engine) as session:
        obj = session.exec(select(Teacher, Subject).where(Teacher.subject_id == Subject.id, Teacher.id == id)).first()
        teacher, subject = obj
        result = {**subject.model_dump(exclude={'teacher_id'}),"teacher": teacher.model_dump()}
        return result


# updating database informations

@app.put('/update-class/{id}')
def update_class(id : int, newclass : ClassInfo):
    with Session(engine) as session :
        obj = session.get(ClassRoom, id)
        obj.sqlmodel_update(newclass.model_dump())
        session.commit()
        session.refresh(obj)
        return obj
    
@app.put('/update-student/{id}')
def update_student(id : int, newStudent : StudentInfo):
    with Session(engine) as session :
        obj = session.get(Student, id)
        obj.sqlmodel_update(newStudent.model_dump())
        session.commit()
        session.refresh(obj)
        return obj
    
@app.put('/update-subject/{id}')
def update_subject(id : int, newSubject : SubjectInfo):
    with Session(engine) as session :
        obj = session.get(Subject, id)
        obj.sqlmodel_update(newSubject.model_dump())
        session.commit()
        session.refresh(obj)
        return obj
    
@app.put('/update-teachert/{id}')
def update_teacher(id : int, newteacher : TeacherInfo):
    with Session(engine) as session :
        obj = session.get(Teacher, id)
        obj.sqlmodel_update(newteacher.model_dump())
        session.commit()
        session.refresh(obj)
        return obj


# deleting informations from the data

@app.delete('/class')
def delete_class(id : int):
    with Session(engine) as session:
        obj = session.get(ClassRoom, id)
        session.delete(obj)
        session.commit()
        return "Class removed successfully"

@app.delete('/student')
def remove_student(id : int):
    with Session(engine) as session:
        obj = session.get(Student, id)
        session.delete(obj)
        session.commit()
        return "Student removed successfully"

@app.delete('/subject')
def delete_subject(id : int):
    with Session(engine) as session:
        obj = session.get(Subject, id)
        session.delete(obj)
        session.commit()
        return "subject removed successfully"

@app.delete('/teacher')
def remove_teacher(id : int):
    with Session(engine) as session:
        obj = session.get(Teacher, id)
        session.delete(obj)
        session.commit()
        return "teacher removed successfully"