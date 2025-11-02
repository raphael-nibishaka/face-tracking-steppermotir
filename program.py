import utils.session
import cv2
import time
import serial

# Connect to Arduino (update COM port / ttyACM as needed)
arduino = serial.Serial('/dev/ttyACM0', 9600, timeout=1)
time.sleep(2)  # Wait for Arduino to initialize

# Load face detector
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

cap = cv2.VideoCapture(0)
prev_command = 'C'

while True:
    ret, frame = cap.read()
    if not ret:
        print("⚠️ Could not access webcam.")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    command = 'C'  # Default: stop/centered

    if len(faces) > 0:
        x, y, w, h = faces[0]  # Track first face
        center_x = x + w // 2
        frame_center = frame.shape[1] // 2
        offset = center_x - frame_center

        # Decide direction based on offset threshold
        if offset > 30:       # Face is right
            command = 'R'
        elif offset < -30:    # Face is left
            command = 'L'

        # Draw rectangle around face
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.putText(frame, f"Command: {command}", (10,30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,0), 2)

    # Send command only if it changed
    if command != prev_command:
        arduino.write(f"{command}\n".encode())
        prev_command = command

    cv2.imshow("Face Tracking Motor Control", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
arduino.close()
