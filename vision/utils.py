import cv2
import math
import mediapipe as mp

def calculate_distance(point1, point2):
    x1, y1 = point1
    x2, y2 = point2
    distance = math.sqrt((x1-x2)**2 + (y1-y2)**2)
    return distance

def draw_text(frame, label, value, position, color = (0, 255, 0)):
    cv2.putText(
                frame,
                f"{label} {value:.2f}",
                position,
                cv2.FONT_HERSHEY_SIMPLEX,  
                0.8,
                color,
                2
            )
    
def draw_drowsy(frame):
    cv2.putText(
        frame,
        "DROWSY",
        (30, 150),                  
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,                        
        (0, 0, 255),                
        2                          
    )