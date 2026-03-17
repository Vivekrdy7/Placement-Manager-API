from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import datetime

class PlacementBase(BaseModel):
    student_id: int
    company_id: int
    salary_package: float

class PlacementCreate(PlacementBase):
    pass

class Placement(PlacementBase):
    id: int
    offer_date: datetime

    class Config:
        orm_mode = True

class StudentBase(BaseModel):
    name: str
    department: str
    cgpa: float
    email: EmailStr
    phone: str
    placement_status: str = "Unplaced"

class StudentCreate(StudentBase):
    pass

class StudentUpdate(BaseModel):
    name: Optional[str] = None
    department: Optional[str] = None
    cgpa: Optional[float] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    placement_status: Optional[str] = None

class Student(StudentBase):
    id: int
    placements: List[Placement] = []

    class Config:
        orm_mode = True

class CompanyBase(BaseModel):
    name: str
    role: str
    package: float
    location: str

class CompanyCreate(CompanyBase):
    pass

class CompanyUpdate(BaseModel):
    name: Optional[str] = None
    role: Optional[str] = None
    package: Optional[float] = None
    location: Optional[str] = None

class Company(CompanyBase):
    id: int
    placements: List[Placement] = []

    class Config:
        orm_mode = True

class Stats(BaseModel):
    total_students: int
    placed_students: int
    unplaced_students: int
    highest_package: float
    average_package: float
