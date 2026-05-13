from pydantic import BaseModel, Field, EmailStr
from typing import Optional, Any, List
from datetime import date, datetime
from uuid import UUID

class PersonnelCreate(BaseModel):
    employee_number: str
    full_name: str
    email: Optional[EmailStr]
    role_classification: str
    crew_assignment: Optional[str]

class PersonnelRead(BaseModel):
    employee_id: UUID
    employee_number: str
    full_name: str
    role_classification: str
    crew_assignment: Optional[str]
    active_status: bool

    class Config:
        orm_mode = True

class ShiftInstanceRead(BaseModel):
    shift_instance_id: UUID
    employee_id: Optional[UUID]
    roster_date: date
    shift_code: str
    start_datetime_utc: datetime
    end_datetime_utc: datetime
    timezone: str
    revision_number: int
    source_type: str

    class Config:
        orm_mode = True

class Rev0Request(BaseModel):
    start_date: date
    end_date: date
    crew_id: Optional[int] = 1

class Rev0Response(BaseModel):
    crew_id: int
    days: List[dict]

    class Config:
        orm_mode = True
