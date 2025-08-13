from sqlalchemy.orm import Session, aliased
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def put_people_id(db: Session, raw_data: schemas.PutPeopleId):
    id: int = raw_data.id
    name: str = raw_data.name

    query = db.query(models.People)
    query = query.filter(and_(models.People.id == id))
    people_edited_record = query.first()

    if people_edited_record:
        for key, value in {"id": id, "name": name}.items():
            setattr(people_edited_record, key, value)

        db.commit()
        db.refresh(people_edited_record)

        people_edited_record = (
            people_edited_record.to_dict()
            if hasattr(people_edited_record, "to_dict")
            else vars(people_edited_record)
        )
    res = {
        "people_edited_record": people_edited_record,
    }
    return res


async def delete_people_id(db: Session, id: int):

    query = db.query(models.People)
    query = query.filter(and_(models.People.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        people_deleted = record_to_delete.to_dict()
    else:
        people_deleted = record_to_delete
    res = {
        "people_deleted": people_deleted,
    }
    return res


async def get_events(db: Session):

    query = db.query(models.Events)

    events_all = query.all()
    events_all = (
        [new_data.to_dict() for new_data in events_all] if events_all else events_all
    )
    res = {
        "events_all": events_all,
    }
    return res


async def get_events_id(db: Session, id: int):

    query = db.query(models.Events)
    query = query.filter(and_(models.Events.id == id))

    events_one = query.first()

    events_one = (
        (events_one.to_dict() if hasattr(events_one, "to_dict") else vars(events_one))
        if events_one
        else events_one
    )

    res = {
        "events_one": events_one,
    }
    return res


async def post_events(db: Session, raw_data: schemas.PostEvents):
    date: datetime.date = raw_data.date
    time: str = raw_data.time
    description: str = raw_data.description

    record_to_be_added = {"date": date, "time": time, "description": description}
    new_events = models.Events(**record_to_be_added)
    db.add(new_events)
    db.commit()
    db.refresh(new_events)
    events_inserted_record = new_events.to_dict()

    res = {
        "events_inserted_record": events_inserted_record,
    }
    return res


async def put_events_id(db: Session, raw_data: schemas.PutEventsId):
    id: int = raw_data.id
    date: datetime.date = raw_data.date
    time: str = raw_data.time
    description: str = raw_data.description

    query = db.query(models.Events)
    query = query.filter(and_(models.Events.id == id))
    events_edited_record = query.first()

    if events_edited_record:
        for key, value in {
            "id": id,
            "date": date,
            "time": time,
            "description": description,
        }.items():
            setattr(events_edited_record, key, value)

        db.commit()
        db.refresh(events_edited_record)

        events_edited_record = (
            events_edited_record.to_dict()
            if hasattr(events_edited_record, "to_dict")
            else vars(events_edited_record)
        )
    res = {
        "events_edited_record": events_edited_record,
    }
    return res


async def delete_events_id(db: Session, id: int):

    query = db.query(models.Events)
    query = query.filter(and_(models.Events.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        events_deleted = record_to_delete.to_dict()
    else:
        events_deleted = record_to_delete
    res = {
        "events_deleted": events_deleted,
    }
    return res


async def get_attendance_records(db: Session):

    query = db.query(models.AttendanceRecords)

    attendance_records_all = query.all()
    attendance_records_all = (
        [new_data.to_dict() for new_data in attendance_records_all]
        if attendance_records_all
        else attendance_records_all
    )
    res = {
        "attendance_records_all": attendance_records_all,
    }
    return res


async def get_attendance_records_id(db: Session, id: int):

    query = db.query(models.AttendanceRecords)
    query = query.filter(and_(models.AttendanceRecords.id == id))

    attendance_records_one = query.first()

    attendance_records_one = (
        (
            attendance_records_one.to_dict()
            if hasattr(attendance_records_one, "to_dict")
            else vars(attendance_records_one)
        )
        if attendance_records_one
        else attendance_records_one
    )

    res = {
        "attendance_records_one": attendance_records_one,
    }
    return res


async def post_attendance_records(db: Session, raw_data: schemas.PostAttendanceRecords):
    person_id: int = raw_data.person_id
    event_id: int = raw_data.event_id
    attendance_datetime: str = raw_data.attendance_datetime

    record_to_be_added = {
        "event_id": event_id,
        "person_id": person_id,
        "attendance_datetime": attendance_datetime,
    }
    new_attendance_records = models.AttendanceRecords(**record_to_be_added)
    db.add(new_attendance_records)
    db.commit()
    db.refresh(new_attendance_records)
    attendance_records_inserted_record = new_attendance_records.to_dict()

    res = {
        "attendance_records_inserted_record": attendance_records_inserted_record,
    }
    return res


async def put_attendance_records_id(
    db: Session, raw_data: schemas.PutAttendanceRecordsId
):
    id: int = raw_data.id
    person_id: int = raw_data.person_id
    event_id: int = raw_data.event_id
    attendance_datetime: str = raw_data.attendance_datetime

    query = db.query(models.AttendanceRecords)
    query = query.filter(and_(models.AttendanceRecords.id == id))
    attendance_records_edited_record = query.first()

    if attendance_records_edited_record:
        for key, value in {
            "id": id,
            "event_id": event_id,
            "person_id": person_id,
            "attendance_datetime": attendance_datetime,
        }.items():
            setattr(attendance_records_edited_record, key, value)

        db.commit()
        db.refresh(attendance_records_edited_record)

        attendance_records_edited_record = (
            attendance_records_edited_record.to_dict()
            if hasattr(attendance_records_edited_record, "to_dict")
            else vars(attendance_records_edited_record)
        )
    res = {
        "attendance_records_edited_record": attendance_records_edited_record,
    }
    return res


async def delete_attendance_records_id(db: Session, id: int):

    query = db.query(models.AttendanceRecords)
    query = query.filter(and_(models.AttendanceRecords.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        attendance_records_deleted = record_to_delete.to_dict()
    else:
        attendance_records_deleted = record_to_delete
    res = {
        "attendance_records_deleted": attendance_records_deleted,
    }
    return res


async def get_people(db: Session):

    query = db.query(models.People)

    people_all = query.all()
    people_all = (
        [new_data.to_dict() for new_data in people_all] if people_all else people_all
    )
    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"response": people_all},
    }
    return res


async def post_people(db: Session, raw_data: schemas.PostPeople):
    name: str = raw_data.name

    record_to_be_added = {"name": name}
    new_people = models.People(**record_to_be_added)
    db.add(new_people)
    db.commit()
    db.refresh(new_people)
    people_inserted_record = new_people.to_dict()

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"test": people_inserted_record},
    }
    return res


async def get_people_id(db: Session, id: int):

    query = db.query(models.People)
    query = query.filter(and_(models.People.id == id))

    people_one = query.first()

    people_one = (
        (people_one.to_dict() if hasattr(people_one, "to_dict") else vars(people_one))
        if people_one
        else people_one
    )

    null_variable: Any = "null"

    raise HTTPException(status_code=400, detail="data no found")
    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"test": people_one},
    }
    return res
