from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean
from sqlalchemy.sql import func
from .database import Base

class Violation(Base):
    __tablename__ = "violations"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    violation_type = Column(String, index=True) # e.g., "No Helmet", "Red Light"
    image_path = Column(String) # Path to evidence image
    video_path = Column(String, nullable=True) # Path to evidence video clip
    
    # Location
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
    location_name = Column(String, nullable=True)
    
    # Vehicle Details
    plate_number = Column(String, index=True, nullable=True)
    vehicle_type = Column(String, nullable=True) # car, motorcycle
    
    status = Column(String, default="new") # new, reviewed, sent

class Camera(Base):
    __tablename__ = "cameras"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    source = Column(String) # RTSP URL or ID
    location = Column(String)
    is_active = Column(Boolean, default=True)
