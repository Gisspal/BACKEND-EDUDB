from fastapi import APIRouter, Depends, HTTPException
from typing import List
from sqlalchemy.orm import Session
from infrastructure.db.context import get_db
from infrastructure.db.unit_model import UnitDB
from infrastructure.db.course_model import CourseDB
from domain.schemas.unit import UnitCreate, UnitUpdate, UnitOut

router = APIRouter()

@router.get("/courses/{course_id}/units", response_model=List[UnitOut])
def list_units_by_course(course_id: int, db: Session = Depends(get_db)):  # Cambiar a int
    if not db.get(CourseDB, course_id):
        raise HTTPException(status_code=404, detail="Course not found")
    return db.query(UnitDB).filter(UnitDB.courseId == course_id).order_by(UnitDB.order).all()  # Cambiar a courseId

@router.get("/units/{unit_id}", response_model=UnitOut)
def get_unit(unit_id: int, db: Session = Depends(get_db)):  # Cambiar a int
    obj = db.get(UnitDB, unit_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Unit not found")
    return obj

@router.post("/units", response_model=UnitOut, status_code=201)
def create_unit(payload: UnitCreate, db: Session = Depends(get_db)):
    if not db.get(CourseDB, payload.courseId):
        raise HTTPException(status_code=404, detail="Course not found")
    obj = UnitDB(**payload.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@router.patch("/units/{unit_id}", response_model=UnitOut)
def update_unit(unit_id: int, payload: UnitUpdate, db: Session = Depends(get_db)):  # Cambiar a int
    obj = db.get(UnitDB, unit_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Unit not found")
    for k, v in payload.dict(exclude_unset=True).items():
        setattr(obj, k, v)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@router.delete("/units/{unit_id}", status_code=204)
def delete_unit(unit_id: int, db: Session = Depends(get_db)):  # Cambiar a int
    obj = db.get(UnitDB, unit_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Unit not found")
    db.delete(obj)
    db.commit()
    return None