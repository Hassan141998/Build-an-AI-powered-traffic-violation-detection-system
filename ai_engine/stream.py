import cv2
import time
import logging
from typing import Union, Generator

logger = logging.getLogger(__name__)

class VideoStream:
    def __init__(self, source: Union[str, int]):
        """
        Initialize Video Stream.
        :param source: Webcam ID (int) or RTSP URL/File Path (str).
        """
        self.source = source
        self.cap = cv2.VideoCapture(source)
        if not self.cap.isOpened():
            logger.error(f"Failed to open video source: {source}")
            raise ValueError(f"Could not open video source {source}")
        
        # Get properties
        self.width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        self.height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        self.fps = self.cap.get(cv2.CAP_PROP_FPS)
        logger.info(f"Initialized stream from {source}. Res: {self.width}x{self.height}, FPS: {self.fps}")

    def get_frames(self) -> Generator[tuple[bool, any], None, None]:
        """
        Yields frames from the video source.
        """
        while True:
            ret, frame = self.cap.read()
            if not ret:
                logger.warning("Failed to read frame or end of stream.")
                self.reconnect() # Simple reconnect logic
                if not self.cap.isOpened():
                    break
                continue
            
            yield ret, frame

    def reconnect(self):
        """Attempts to reconnect to the stream."""
        logger.info(f"Attempting to reconnect to {self.source}...")
        self.cap.release()
        time.sleep(2)
        self.cap = cv2.VideoCapture(self.source)
        if self.cap.isOpened():
            logger.info("Reconnected successfully.")
        else:
            logger.error("Reconnect failed.")

    def release(self):
        self.cap.release()
