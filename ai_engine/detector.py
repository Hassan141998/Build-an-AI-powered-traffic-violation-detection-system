from ultralytics import YOLO
import logging
from .config import Config

logger = logging.getLogger(__name__)

class ObjectDetector:
    def __init__(self, model_path=None):
        self.model_path = model_path or Config.YOLO_MODEL_PATH
        logger.info(f"Loading YOLO model from {self.model_path}...")
        try:
            self.model = YOLO(self.model_path)
            logger.info("YOLO model loaded successfully.")
        except Exception as e:
            logger.error(f"Failed to load YOLO model: {e}")
            raise

    def detect(self, frame):
        """
        Run inference on a frame.
        Returns result object from Ultralytics.
        """
        # conf=Config.CONFIDENCE_THRESHOLD, iou=Config.IOU_THRESHOLD
        results = self.model(frame, verbose=False, conf=Config.CONFIDENCE_THRESHOLD, iou=Config.IOU_THRESHOLD)
        return results[0] # Return result for the first (only) image

    def filter_classes(self, result, classes_of_interest):
        """
        Filter detections by class IDs.
        COCO classes: 2=car, 3=motorcycle, 5=bus, 7=truck (approx)
        """
        filtered_boxes = []
        for box in result.boxes:
            cls_id = int(box.cls[0])
            if cls_id in classes_of_interest:
                filtered_boxes.append(box)
        return filtered_boxes
