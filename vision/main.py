import cv2
import mediapipe as mp

from face_mesh import FaceMeshDetector


def main():

    # Create FaceMeshDetector object
    mesh = FaceMeshDetector()

    # Helper functions to visually represent landmarks
    drawing_utils = mp.solutions.drawing_utils
    drawing_styles = mp.solutions.drawing_styles
    face_mesh = mp.solutions.face_mesh

    # 1 = Webcam
    cap = cv2.VideoCapture(1)

    # Error handling for Webcam
    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    # Main loop
    while True:

        # obtain frame
        ret, frame = cap.read()

        # Error handling for capturing frames
        if not ret:
            print("Error: Failed to capture frame.")
            break
        
        # Instantiate MediaPipe object with the current frames from Webcam
        results = mesh.detect_landmarks(frame)

        # multi_face_landmarks uses 478 3D points and uses geometry to track distance between certain facial features. 
        # Since the Face mesh class operates for non static images, it can also track movements. 
        # These 3D points that form a face are stored in a list
        if results.multi_face_landmarks:

            # We can now traverse through all faces
            for landmarks in results.multi_face_landmarks:
                
                
                drawing_utils.draw_landmarks(   # MediaPipe helper function to draw a face from points
                    image = frame, # draw onto the current frame
                    landmark_list = landmarks, # populate list of faces
                    connections = face_mesh.FACEMESH_TESSELATION, # MediaPipe can map certain points to the next point, creating shapes via FACEMESH_TESSALATION
                    landmark_drawing_spec = None,  # Facial Mesh will be default color. Other important features will be highlighted later
                    connection_drawing_spec = drawing_styles.get_default_face_mesh_tesselation_style()  # We are using the default style for FACEMESH_TESSALATION
                )

        # Title for project winodw
        cv2.imshow("Driver Alertness System", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()