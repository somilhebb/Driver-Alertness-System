import cv2
import mediapipe as mp

class FaceDetector:
    """ Uses MediaPipe to handle all cases of face detection. This class is only responsible for detecting faces,
        it does not draw anything. """
    
    def __init__(self):
        # Shortcut to MediaPipe's face detection module
        self.mp_face_detection = mp.solutions.face_detection

        # Initializes the faee detector
        # model_selection determines the optimization level (0 = faces within 2 meters, 1 = faces further away from 2 meters)
        # The mimimum detection confidence should be between 0-1, so we choose 0.5
        self.detector = self.mp_face_detection.FaceDetection(
            model_selection=0,
            min_detection_confidence=0.5
        )

    def detect_faces(self, frame):

        # OpenCV uses BGR, MediaPipe use RGB
        # Process conversion before running the detector
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
        results = self.detector.process(rgb_frame)

        # Return results to caller 
        return results