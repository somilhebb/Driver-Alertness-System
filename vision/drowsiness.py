from utils import draw_drowsy, draw_text

'''
    Updates state variable responsible for counting how many frames the eyes are closed. 
    This is based on the average EAR between the two eyes. I set the EAR_THRESHOLD to be 0.2, which tends to be
    the average value when I slightly squint my eyes. DROWSY_FRAMES is the maximum amount of continous frames the average
    EAR can be under the EAR_THRESHOLD. It measures how long the user's eyes are closed. 
'''

# Minimum number to determine if the eyes are closed
EAR_THRESHOLD = 0.20
# Minimum frames to consider the driver to be drowsy
DROWSY_FRAMES = 30 

def update_drowsy(frame, avg_ear, frame_count):
# If average of the two eyes are below this number, we increment the state variable. This accounts for how long (in terms of frames) the eyes are shut
    if avg_ear < EAR_THRESHOLD:
        frame_count += 1
    else:
        frame_count = 0
    
    # Display the closed frame count 
    draw_text(frame, "CLOSED_FRAMES", frame_count, (30, 120))

    # Boolean value if closed_frames > threshold
    drowsy = frame_count >= DROWSY_FRAMES

    # Display the red text if true
    if drowsy:
        draw_drowsy(frame)

    return frame_count, drowsy