from serial_com import ESP32
import cv2
import mediapipe as mp
from utils import draw_drowsy, draw_text    
from eye_detection import calculate_ear
from drowsiness import update_drowsy
from face_mesh import FaceMeshDetector

# ID points for left and right eye
LEFT_EYE = [33, 160, 158, 133, 153, 144]
RIGHT_EYE = [362, 385, 387, 263, 373, 380]



def main():

    # Create FaceMeshDetector object
    mesh = FaceMeshDetector()

    # Helper functions to visually represent landmarks
    drawing_utils = mp.solutions.drawing_utils
    drawing_styles = mp.solutions.drawing_styles
    face_mesh = mp.solutions.face_mesh

    # 1 = Webcam
    cap = cv2.VideoCapture(1)

    # ESP32 object with corresponding port
    esp32 = ESP32("/dev/cu.usbserial-0001")

    # Error handling for Webcam
    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    # We handle the number of frames that the eyes are closed by using a state variable
    closed_frames = 0
    # State variable that keeps track of whether the previous frame is drowsy or awake. This prevents sending the same identical serial message
    previous_state = None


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

            # Get dimensions from frame
            height, width, _ = frame.shape

            # Get the EARs from our eye_detection function
            left_ear, right_ear, average_ear = calculate_ear(
                frame,
                landmarks,
                width,
                height
            )

            # Get drowsy state by imputing EAR and state variable closed_frames
            closed_frames, drowsy = update_drowsy(
                frame,
                average_ear,
                closed_frames
            )
            
            if drowsy != previous_state:

                if drowsy:
                    esp32.send_message("DROWSY")
                else:
                    esp32.send_message("AWAKE")

                previous_state = drowsy


        # Title for project winodw
        cv2.imshow("Driver Alertness System", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    esp32.close()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()