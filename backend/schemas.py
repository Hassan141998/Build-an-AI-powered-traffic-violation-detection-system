from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class ViolationBase(BaseModel):
    violation_type: str
    image_path: str
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    place_name: Optional[str] = None
    plate_number: Optional[str] = None
    vehicle_type: Optional[str] = None

class ViolationCreate(ViolationBase):
    pass

class Violation(ViolationBase):
    id: int
    timestamp: datetime
    status: str

    class Config:
        orm_mode = True

class CameraBase(BaseModel):
    name: str
    source: str
    location: str
    is_active: bool = True

class CameraCreate(CameraBase):
    pass

class Camera(CameraBase):
    id: int

    class Config:
        orm_mode = True
