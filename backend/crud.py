from sqlalchemy.orm import Session
from . import models, schemas

def get_violations(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Violation).order_by(models.Violation.timestamp.desc()).offset(skip).limit(limit).all()

def create_violation(db: Session, violation: schemas.ViolationCreate):
    db_violation = models.Violation(**violation.dict())
    db.add(db_violation)
    db.commit()
    db.refresh(db_violation)
    return db_violation

def get_cameras(db: Session):
    return db.query(models.Camera).all()

def create_camera(db: Session, camera: schemas.CameraCreate):
    db_camera = models.Camera(**camera.dict())
    db.add(db_camera)
    db.commit()
    db.refresh(db_camera)
    return db_camera
