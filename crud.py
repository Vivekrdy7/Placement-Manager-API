from sqlalchemy.orm import Session
import models, schemas

from sqlalchemy import func

# Student CRUD
def get_student(db: Session, student_id: int):
    return db.query(models.Student).filter(models.Student.id == student_id).first()

def get_students(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Student).offset(skip).limit(limit).all()

def create_student(db: Session, student: schemas.StudentCreate):
    db_student = models.Student(**student.dict())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student

def update_student(db: Session, student_id: int, student: schemas.StudentUpdate):
    db_student = get_student(db, student_id)
    if not db_student:
        return None
    for key, value in student.dict(exclude_unset=True).items():
        setattr(db_student, key, value)
    db.commit()
    db.refresh(db_student)
    return db_student

def delete_student(db: Session, student_id: int):
    db_student = get_student(db, student_id)
    if db_student:
        db.delete(db_student)
        db.commit()
    return db_student

# Company CRUD
def get_companies(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Company).offset(skip).limit(limit).all()

def get_company(db: Session, company_id: int):
    return db.query(models.Company).filter(models.Company.id == company_id).first()

def create_company(db: Session, company: schemas.CompanyCreate):
    db_company = models.Company(**company.dict())
    db.add(db_company)
    db.commit()
    db.refresh(db_company)
    return db_company

def update_company(db: Session, company_id: int, company: schemas.CompanyUpdate):
    db_company = get_company(db, company_id)
    if not db_company:
        return None
    for key, value in company.dict(exclude_unset=True).items():
        setattr(db_company, key, value)
    db.commit()
    db.refresh(db_company)
    return db_company

def delete_company(db: Session, company_id: int):
    db_company = get_company(db, company_id)
    if db_company:
        db.delete(db_company)
        db.commit()
    return db_company

# Placement CRUD
def create_placement(db: Session, placement: schemas.PlacementCreate):
    db_placement = models.PlacementRecord(**placement.dict())
    db.add(db_placement)
    
    # Update student status
    student = db.query(models.Student).filter(models.Student.id == placement.student_id).first()
    if student:
        student.placement_status = "Placed"
    
    db.commit()
    db.refresh(db_placement)
    return db_placement

def get_placed_students(db: Session):
    return db.query(models.Student).filter(models.Student.placement_status == "Placed").all()

def get_unplaced_students(db: Session):
    return db.query(models.Student).filter(models.Student.placement_status == "Unplaced").all()

# Stats
def get_stats(db: Session):
    total_students = db.query(models.Student).count()
    placed_students = db.query(models.Student).filter(models.Student.placement_status == "Placed").count()
    unplaced_students = total_students - placed_students
    
    highest_package = db.query(func.max(models.PlacementRecord.salary_package)).scalar() or 0.0
    average_package = db.query(func.avg(models.PlacementRecord.salary_package)).scalar() or 0.0
    
    return {
        "total_students": total_students,
        "placed_students": placed_students,
        "unplaced_students": unplaced_students,
        "highest_package": highest_package,
        "average_package": average_package
    }
