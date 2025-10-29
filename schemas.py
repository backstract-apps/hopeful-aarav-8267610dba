from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    name: Optional[str]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    name: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Pets(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    species: Optional[str]=None
    breed: Optional[str]=None
    date_of_birth: Optional[datetime.date]=None
    weight_kg: Optional[float]=None


class ReadPets(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    species: Optional[str]=None
    breed: Optional[str]=None
    date_of_birth: Optional[datetime.date]=None
    weight_kg: Optional[float]=None
    class Config:
        from_attributes = True


class Vaccinations(BaseModel):
    pet_id: Optional[int]=None
    vaccine_name: Optional[str]=None
    date_administered: Optional[datetime.date]=None
    next_due_date: Optional[datetime.date]=None


class ReadVaccinations(BaseModel):
    pet_id: Optional[int]=None
    vaccine_name: Optional[str]=None
    date_administered: Optional[datetime.date]=None
    next_due_date: Optional[datetime.date]=None
    class Config:
        from_attributes = True


class MedicalRecords(BaseModel):
    pet_id: Optional[int]=None
    record_date: Optional[Any]=None
    diagnosis: Optional[str]=None
    notes: Optional[str]=None


class ReadMedicalRecords(BaseModel):
    pet_id: Optional[int]=None
    record_date: Optional[Any]=None
    diagnosis: Optional[str]=None
    notes: Optional[str]=None
    class Config:
        from_attributes = True


class Appointments(BaseModel):
    pet_id: Optional[int]=None
    appointment_datetime: Optional[Any]=None
    reason: Optional[str]=None
    status: Optional[str]=None


class ReadAppointments(BaseModel):
    pet_id: Optional[int]=None
    appointment_datetime: Optional[Any]=None
    reason: Optional[str]=None
    status: Optional[str]=None
    class Config:
        from_attributes = True


class Reminders(BaseModel):
    user_id: Optional[int]=None
    pet_id: Optional[int]=None
    reminder_datetime: Optional[Any]=None
    message: Optional[str]=None
    is_completed: Optional[int]=None


class ReadReminders(BaseModel):
    user_id: Optional[int]=None
    pet_id: Optional[int]=None
    reminder_datetime: Optional[Any]=None
    message: Optional[str]=None
    is_completed: Optional[int]=None
    class Config:
        from_attributes = True




class PostReminders(BaseModel):
    user_id: Optional[int]=None
    pet_id: Optional[int]=None
    reminder_datetime: Optional[str]=None
    message: Optional[str]=None
    is_completed: Optional[int]=None

    class Config:
        from_attributes = True



class PutPetsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    name: Optional[str]=None
    species: Optional[str]=None
    breed: Optional[str]=None
    date_of_birth: Optional[Any]=None
    weight_kg: Optional[Any]=None

    class Config:
        from_attributes = True



class PostPets(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    species: Optional[str]=None
    breed: Optional[str]=None
    date_of_birth: Optional[str]=None
    weight_kg: Optional[str]=None

    class Config:
        from_attributes = True



class PostMedicalRecords(BaseModel):
    pet_id: Optional[int]=None
    record_date: Optional[str]=None
    diagnosis: Optional[str]=None
    notes: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    name: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostAppointments(BaseModel):
    pet_id: Optional[int]=None
    appointment_datetime: Optional[str]=None
    reason: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PostVaccinations(BaseModel):
    pet_id: Optional[int]=None
    vaccine_name: Optional[str]=None
    date_administered: Optional[Any]=None
    next_due_date: Optional[Any]=None

    class Config:
        from_attributes = True



class PutVaccinationsId(BaseModel):
    id: Optional[int]=None
    pet_id: Optional[int]=None
    vaccine_name: Optional[str]=None
    date_administered: Optional[Any]=None
    next_due_date: Optional[Any]=None

    class Config:
        from_attributes = True



class PutMedicalRecordsId(BaseModel):
    id: Optional[int]=None
    pet_id: Optional[int]=None
    record_date: Optional[str]=None
    diagnosis: Optional[str]=None
    notes: Optional[str]=None

    class Config:
        from_attributes = True



class PutAppointmentsId(BaseModel):
    id: Optional[int]=None
    pet_id: Optional[int]=None
    appointment_datetime: Optional[str]=None
    reason: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    name: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRemindersId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    pet_id: Optional[int]=None
    reminder_datetime: Optional[str]=None
    message: Optional[str]=None
    is_completed: Optional[int]=None

    class Config:
        from_attributes = True

