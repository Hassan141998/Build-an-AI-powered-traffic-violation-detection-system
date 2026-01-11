import cv2
import time
import logging
from .config import Config
from .stream import VideoStream
from .detector import ObjectDetector
from .ocr import PlateRecognizer
from .classifier import AttributeClassifier

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("AI_Engine")

def main():
    # Initialize components
    stream = VideoStream(Config.DEFAULT_CAMERA_SOURCE)
    detector = ObjectDetector()
    ocr = PlateRecognizer()
    classifier = AttributeClassifier()
    
    Config.setup_dirs()
    
    logger.info("Starting AI Traffic Violation Detection...")
    
    try:
        for ret, frame in stream.get_frames():
            if not ret:
                break
            
            # 1. Object Detection & Tracking
            # We use the detector's model directly for tracking if needed, or just detect for now
            # results = detector.detect(frame) 
            # Ideally use model.track(frame, persist=True)
            results = detector.model.track(frame, persist=True, verbose=False, conf=Config.CONFIDENCE_THRESHOLD)[0]
            
            annotated_frame = results.plot()
            
            # 2. Process Detections
            if results.boxes:
                for box in results.boxes:
                    cls_id = int(box.cls[0])
                    conf = float(box.conf[0])
                    xyxy = box.xyxy[0].cpu().numpy()
                    track_id = int(box.id[0]) if box.id is not None else -1
                    
                    label = results.names[cls_id]
                    
                    # Logic for different vehicle types
                    if label == 'motorcycle':
                        # Crop rider
                        x1, y1, x2, y2 = map(int, xyxy)
                        rider_crop = frame[y1:y2, x1:x2]
                        if not classifier.check_helmet(rider_crop):
                            logger.warning(f"VIOLATION: No Helmet detected for ID {track_id}!")
                            # TODO: Save evidence
                            
                    elif label in ['car', 'truck', 'bus']:
                        # License Plate Recognition (Usually OCR needs a separate detection step for 'license_plate' class)
                        # Here we simulate by taking the bottom area or using a dedicated LP detector
                        # For now, let's assume we have a crop.
                        pass

            # 3. Visualization
            cv2.imshow("Traffic System AI", annotated_frame)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
                
    except KeyboardInterrupt:
        logger.info("Stopping...")
    finally:
        stream.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
