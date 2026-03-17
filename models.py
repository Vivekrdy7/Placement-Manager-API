from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from database import Base

from datetime import datetime

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    department = Column(String)
    cgpa = Column(Float)
    email = Column(String, unique=True, index=True)
    phone = Column(String)
    placement_status = Column(String, default="Unplaced") # Placed, Unplaced

    placements = relationship("PlacementRecord", back_populates="student")

class Company(Base):
    __tablename__ = "companies"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    role = Column(String)
    package = Column(Float)
    location = Column(String)

    placements = relationship("PlacementRecord", back_populates="company")

class PlacementRecord(Base):
    __tablename__ = "placements"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    company_id = Column(Integer, ForeignKey("companies.id"))
    offer_date = Column(DateTime, default=datetime.utcnow)
    salary_package = Column(Float)

    student = relationship("Student", back_populates="placements")
    company = relationship("Company", back_populates="placements")
