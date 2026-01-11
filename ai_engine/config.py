import os

class Config:
    # Model Paths
    YOLO_MODEL_PATH = "yolov8n.pt"  # Will be downloaded automatically by ultralytics
    HELMET_MODEL_PATH = "runs/detect/helmet_model/weights/best.pt" # Placeholder for custom model
    OCR_LANG = "en"

    # Detection Thresholds
    CONFIDENCE_THRESHOLD = 0.5
    IOU_THRESHOLD = 0.45

    # Violations
    ENABLE_HELMET_DETECTION = True
    ENABLE_SEATBELT_DETECTION = True # May require specific model or huge crop
    ENABLE_PHONE_DETECTION = True
    
    # Camera
    DEFAULT_CAMERA_SOURCE = "0" # "0" for webcam, or RTSP url
    
    # Backend
    BACKEND_URL = "http://localhost:8000"
    API_KEY = os.getenv("API_KEY", "dev_secret")

    # Storage
    EVIDENCE_DIR = "evidence"
    
    @staticmethod
    def setup_dirs():
        os.makedirs(Config.EVIDENCE_DIR, exist_ok=True)
