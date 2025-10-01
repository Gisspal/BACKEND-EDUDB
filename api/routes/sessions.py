from fastapi import APIRouter, Depends, HTTPException
from typing import List
from sqlalchemy.orm import Session
from infrastructure.db.context import get_db
from infrastructure.db.session_model import SessionDB
from infrastructure.db.week_model import WeekDB
from domain.schemas.session import SessionCreate, SessionUpdate, SessionOut

router = APIRouter()

@router.get("/weeks/{week_id}/sessions", response_model=List[SessionOut])
def list_sessions_by_week(week_id: int, db: Session = Depends(get_db)):  # Cambiar a int
    if not db.get(WeekDB, week_id):
        raise HTTPException(status_code=404, detail="Week not found")
    return db.query(SessionDB).filter(SessionDB.weekId == week_id).order_by(SessionDB.order).all()  # Cambiar a weekId

@router.get("/sessions/{session_id}", response_model=SessionOut)
def get_session(session_id: int, db: Session = Depends(get_db)):  # Cambiar a int
    obj = db.get(SessionDB, session_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Session not found")
    return obj

@router.post("/sessions", response_model=SessionOut, status_code=201)
def create_session(payload: SessionCreate, db: Session = Depends(get_db)):
    if not db.get(WeekDB, payload.weekId):
        raise HTTPException(status_code=404, detail="Week not found")
    obj = SessionDB(**payload.model_dump())  # Cambiar de dict() a model_dump()
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@router.patch("/sessions/{session_id}", response_model=SessionOut)
def update_session(session_id: int, payload: SessionUpdate, db: Session = Depends(get_db)):  # Cambiar a int
    obj = db.get(SessionDB, session_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Session not found")
    for k, v in payload.model_dump(exclude_unset=True).items():  # Cambiar de dict() a model_dump()
        setattr(obj, k, v)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@router.delete("/sessions/{session_id}", status_code=204)
def delete_session(session_id: int, db: Session = Depends(get_db)):  # Cambiar a int                 
    obj = db.get(SessionDB, session_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Session not found")
    db.delete(obj)
    db.commit()
    return None