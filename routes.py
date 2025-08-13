from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.put('/people/id/')
async def put_people_id(raw_data: schemas.PutPeopleId, db: Session = Depends(get_db)):
    try:
        return await service.put_people_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/people/id')
async def delete_people_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_people_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/events/')
async def get_events(db: Session = Depends(get_db)):
    try:
        return await service.get_events(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/events/id')
async def get_events_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_events_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/events/')
async def post_events(raw_data: schemas.PostEvents, db: Session = Depends(get_db)):
    try:
        return await service.post_events(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/events/id/')
async def put_events_id(raw_data: schemas.PutEventsId, db: Session = Depends(get_db)):
    try:
        return await service.put_events_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/events/id')
async def delete_events_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_events_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/attendance_records/')
async def get_attendance_records(db: Session = Depends(get_db)):
    try:
        return await service.get_attendance_records(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/attendance_records/id')
async def get_attendance_records_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_attendance_records_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/attendance_records/')
async def post_attendance_records(raw_data: schemas.PostAttendanceRecords, db: Session = Depends(get_db)):
    try:
        return await service.post_attendance_records(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/attendance_records/id/')
async def put_attendance_records_id(raw_data: schemas.PutAttendanceRecordsId, db: Session = Depends(get_db)):
    try:
        return await service.put_attendance_records_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/attendance_records/id')
async def delete_attendance_records_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_attendance_records_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/people/')
async def get_people(db: Session = Depends(get_db)):
    try:
        return await service.get_people(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/people/')
async def post_people(raw_data: schemas.PostPeople, db: Session = Depends(get_db)):
    try:
        return await service.post_people(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/people/id')
async def get_people_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_people_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

