from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class People(BaseModel):
    name: Optional[str]=None


class ReadPeople(BaseModel):
    name: Optional[str]=None
    class Config:
        from_attributes = True


class Events(BaseModel):
    date: Optional[datetime.date]=None
    time: Optional[str]=None
    description: Optional[str]=None


class ReadEvents(BaseModel):
    date: Optional[datetime.date]=None
    time: Optional[str]=None
    description: Optional[str]=None
    class Config:
        from_attributes = True


class AttendanceRecords(BaseModel):
    person_id: Optional[int]=None
    event_id: Optional[int]=None
    attendance_datetime: Optional[Any]=None


class ReadAttendanceRecords(BaseModel):
    person_id: Optional[int]=None
    event_id: Optional[int]=None
    attendance_datetime: Optional[Any]=None
    class Config:
        from_attributes = True




class PutPeopleId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None

    class Config:
        from_attributes = True



class PostEvents(BaseModel):
    date: Optional[Any]=None
    time: Optional[str]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True



class PutEventsId(BaseModel):
    id: Optional[int]=None
    date: Optional[Any]=None
    time: Optional[str]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True



class PostAttendanceRecords(BaseModel):
    person_id: Optional[int]=None
    event_id: Optional[int]=None
    attendance_datetime: Optional[str]=None

    class Config:
        from_attributes = True



class PutAttendanceRecordsId(BaseModel):
    id: Optional[int]=None
    person_id: Optional[int]=None
    event_id: Optional[int]=None
    attendance_datetime: Optional[str]=None

    class Config:
        from_attributes = True



class PostPeople(BaseModel):
    name: Optional[str]=None

    class Config:
        from_attributes = True

