from paddleocr import PaddleOCR
import logging
from .config import Config
import cv2
import numpy as np

logger = logging.getLogger(__name__)

class PlateRecognizer:
    def __init__(self):
        """
        Initialize PaddleOCR.
        NOTE: This might download models on first run (~20MB).
        """
        logger.info("Initializing PaddleOCR...")
        # use_gpu=False for broad compatibility unless configured
        self.ocr = PaddleOCR(use_angle_cls=True, lang=Config.OCR_LANG, show_log=False)
        logger.info("PaddleOCR initialized.")

    def recognize(self, plate_crop: np.ndarray):
        """
        Recognize text in a license plate image crop.
        """
        if plate_crop is None or plate_crop.size == 0:
            return ""
        
        # Run OCR
        result = self.ocr.ocr(plate_crop, cls=True)
        
        # Parse result: result = [[[[points], [text, conf]], ...]]
        detected_text = ""
        max_conf = 0.0
        
        if result and result[0]:
            for line in result[0]:
                text, conf = line[1]
                # Simple logic: take the longest text or highest conf
                # Concatenate lines if multi-line plate
                if conf > 0.5:
                    detected_text += text + " "
        
        return detected_text.strip()
