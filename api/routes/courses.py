from fastapi import APIRouter, Depends, HTTPException
from typing import List
from sqlalchemy.orm import Session, joinedload
from infrastructure.db.context import get_db
from infrastructure.db.course_model import CourseDB
from infrastructure.db.student_model import StudentDB
from domain.schemas.course import CourseCreate, CourseUpdate, CourseOut
from domain.schemas.student import StudentOut

router = APIRouter()

@router.get("/courses", response_model=List[CourseOut])
def list_courses(db: Session = Depends(get_db)):
    # Trae students para que CourseOut los serialice
    q = db.query(CourseDB).options(joinedload(CourseDB.students))
    return q.all()

@router.get("/courses/{course_id}", response_model=CourseOut)
def get_course(course_id: int, db: Session = Depends(get_db)):  # Cambiar a int
    obj = (
        db.query(CourseDB)
        .options(joinedload(CourseDB.students))
        .filter(CourseDB.id == course_id)
        .first()
    )
    if not obj:
        raise HTTPException(status_code=404, detail="Course not found")
    return obj

@router.post("/courses", response_model=CourseOut, status_code=201)
def create_course(payload: CourseCreate, db: Session = Depends(get_db)):
    obj = CourseDB(**payload.model_dump())  # Cambiar de dict() a model_dump()
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@router.patch("/courses/{course_id}", response_model=CourseOut)
def update_course(course_id: int, payload: CourseUpdate, db: Session = Depends(get_db)):  # Cambiar a int
    obj = db.get(CourseDB, course_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Course not found")
    for k, v in payload.model_dump(exclude_unset=True).items():  # Cambiar de dict() a model_dump()
        setattr(obj, k, v)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

# Matrícula M2M
@router.post("/courses/{course_id}/enroll/{student_id}", response_model=CourseOut)
def enroll_student(course_id: int, student_id: int, db: Session = Depends(get_db)):  # Cambiar a int
    course = (
        db.query(CourseDB)
        .options(joinedload(CourseDB.students))
        .filter(CourseDB.id == course_id)
        .first()
    )
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    student = db.get(StudentDB, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    if student not in course.students:
        course.students.append(student)
        db.add(course)
        db.commit()
        db.refresh(course)
    return course

@router.get("/courses/{course_id}/students", response_model=List[StudentOut])
def list_course_students(course_id: int, db: Session = Depends(get_db)):  # Cambiar a int
    course = (
        db.query(CourseDB)
        .options(joinedload(CourseDB.students))
        .filter(CourseDB.id == course_id)
        .first()
    )
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course.students

@router.delete("/courses/{course_id}/unenroll/{student_id}", response_model=CourseOut)
def unenroll_student(course_id: int, student_id: int, db: Session = Depends(get_db)):  # Cambiar a int
    course = (
        db.query(CourseDB)
        .options(joinedload(CourseDB.students))
        .filter(CourseDB.id == course_id)
        .first()
    )
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    student = db.get(StudentDB, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    if student in course.students:
        course.students.remove(student)
        db.add(course)
        db.commit()
        db.refresh(course)
    return course

@router.delete("/courses/{course_id}", status_code=204)
def delete_course(course_id: int, db: Session = Depends(get_db)):  # Agregar endpoint faltante
    obj = db.get(CourseDB, course_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Course not found")
    db.delete(obj)
    db.commit()
    return None