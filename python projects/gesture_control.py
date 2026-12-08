import cv2
import mediapipe as mp
import pyautogui

# Initialize Mediapipe
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hands.Hands(max_num_hands=2)

# Start webcam
cap = cv2.VideoCapture(0)

# Screen width and height (for gesture zones)
screen_w, screen_h = pyautogui.size()

while True:
    success, img = cap.read()
    if not success:
        break

    # Flip the image (mirror view)
    img = cv2.flip(img, 1)
    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(img, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            landmarks = hand_landmarks.landmark

            # Get coordinates of the index fingertip
            index_finger = landmarks[8]
            x = int(index_finger.x * img.shape[1])
            y = int(index_finger.y * img.shape[0])

            cv2.circle(img, (x, y), 10, (0, 255, 0), cv2.FILLED)

            # Gesture logic
            if x < img.shape[1] / 3:
                pyautogui.press("left")
                cv2.putText(img, "LEFT", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (255,0,0), 3)
            elif x > img.shape[1] * 2 / 3:
                pyautogui.press("right")
                cv2.putText(img, "RIGHT", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (255,0,0), 3)
            elif y < img.shape[0] / 3:
                pyautogui.press("up")
                cv2.putText(img, "JUMP", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (255,0,0), 3)
            elif y > img.shape[0] * 2 / 3:
                pyautogui.press("down")
                cv2.putText(img, "SLIDE", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (255,0,0), 3)

    cv2.imshow("Gesture Control", img)

    # Exit on pressing 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()


 