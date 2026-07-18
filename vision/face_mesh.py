import cv2
import mediapipe as mp


class FaceMeshDetector:
    """ Uses MediaPipe to handle all cases of facial landmarks. This class is only responsible for detecting faces,
        it does not draw anything. 
        Facial landmarks are coordinates that get mapped together along prominent features of someone's face. This step is vital as we
        need to later on detect eyes.   
        """
    def __init__(self):
        # Shortcut to MediaPipe's face detection module
        self.mp_face_mesh = mp.solutions.face_mesh

        # Intializes detection for facial landmarks
        self.detector = self.mp_face_mesh.FaceMesh(
            static_image_mode=False,        # We are using livecam, so the image is not static
            max_num_faces=1,                # This project only involves one face / one person
            refine_landmarks=True,          # Improves accuracy
            min_detection_confidence=0.5,   # This variable should be between 0 and 1
            min_tracking_confidence=0.5     # This variable should be between 0 and 1 as well
        )

    def detect_landmarks(self, frame):

        # OpenCV uses BGR, MediaPipe use RGB
        # Process conversion before running the detector
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Process the frame and detect
        results = self.detector.process(rgb_frame)

        return results


