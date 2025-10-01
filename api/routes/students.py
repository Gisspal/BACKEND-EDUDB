from fastapi import APIRouter, Depends, HTTPException
from typing import List
from sqlalchemy.orm import Session
from infrastructure.db.context import get_db
from infrastructure.db.student_model import StudentDB
from domain.schemas.student import StudentCreate, StudentUpdate, StudentOut

router = APIRouter()

@router.get("/students", response_model=List[StudentOut])
def list_students(db: Session = Depends(get_db)):
    return db.query(StudentDB).all()

@router.get("/students/{student_id}", response_model=StudentOut)
def get_student(student_id: int, db: Session = Depends(get_db)):  # Cambiar a int
    obj = db.get(StudentDB, student_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Student not found")
    return obj

@router.post("/students", response_model=StudentOut, status_code=201)
def create_student(payload: StudentCreate, db: Session = Depends(get_db)):
    if db.query(StudentDB).filter(StudentDB.email == payload.email).first():
        raise HTTPException(status_code=409, detail="Email already exists")
    obj = StudentDB(**payload.model_dump())  # Cambiar de dict() a model_dump()
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@router.patch("/students/{student_id}", response_model=StudentOut)
def update_student(student_id: int, payload: StudentUpdate, db: Session = Depends(get_db)):  # Cambiar a int
    obj = db.get(StudentDB, student_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Student not found")
    for k, v in payload.model_dump(exclude_unset=True).items():  # Cambiar de dict() a model_dump()
        setattr(obj, k, v)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@router.delete("/students/{student_id}", status_code=204)
def delete_student(student_id: int, db: Session = Depends(get_db)):  # Agregar endpoint faltante
    obj = db.get(StudentDB, student_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Student not found")
    db.delete(obj)
    db.commit()
    return None