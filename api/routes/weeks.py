from fastapi import APIRouter, Depends, HTTPException
from typing import List
from sqlalchemy.orm import Session
from infrastructure.db.context import get_db
from infrastructure.db.week_model import WeekDB
from infrastructure.db.unit_model import UnitDB
from domain.schemas.week import WeekCreate, WeekUpdate, WeekOut

router = APIRouter()

@router.get("/units/{unit_id}/weeks", response_model=List[WeekOut])
def list_weeks_by_unit(unit_id: int, db: Session = Depends(get_db)):  # Cambiar a int
    if not db.get(UnitDB, unit_id):
        raise HTTPException(status_code=404, detail="Unit not found")
    return db.query(WeekDB).filter(WeekDB.unitId == unit_id).order_by(WeekDB.order).all()  # Cambiar a unitId

@router.get("/weeks/{week_id}", response_model=WeekOut)
def get_week(week_id: int, db: Session = Depends(get_db)):  # Cambiar a int
    obj = db.get(WeekDB, week_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Week not found")
    return obj

@router.post("/weeks", response_model=WeekOut, status_code=201)
def create_week(payload: WeekCreate, db: Session = Depends(get_db)):
    if not db.get(UnitDB, payload.unitId):
        raise HTTPException(status_code=404, detail="Unit not found")
    obj = WeekDB(**payload.model_dump())  # Cambiar de dict() a model_dump()
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@router.patch("/weeks/{week_id}", response_model=WeekOut)
def update_week(week_id: int, payload: WeekUpdate, db: Session = Depends(get_db)):  # Cambiar a int
    obj = db.get(WeekDB, week_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Week not found")
    for k, v in payload.model_dump(exclude_unset=True).items():  # Cambiar de dict() a model_dump()
        setattr(obj, k, v)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@router.delete("/weeks/{week_id}", status_code=204)
def delete_week(week_id: int, db: Session = Depends(get_db)):  # Cambiar a int
    obj = db.get(WeekDB, week_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Week not found")
    db.delete(obj)
    db.commit()
    return None