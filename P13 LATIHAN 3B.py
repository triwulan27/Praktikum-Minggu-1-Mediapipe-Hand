import cv2
import mediapipe as mp

cap = cv2.VideoCapture(0)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

while True:
    success, img = cap.read()
    if not success:
        break

    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(imgRGB)

    if results.multi_hand_landmarks and results.multi_handedness:
        for hand_landmarks, handedness in zip(
                results.multi_hand_landmarks,
                results.multi_handedness):

            label = handedness.classification[0].label  # Left / Right

            wrist = hand_landmarks.landmark[0]
            thumb = hand_landmarks.landmark[4]

            # bandingkan posisi x ibu jari dan pergelangan
            if label == "Right":
                depan = thumb.x < wrist.x
            else:  # Left hand
                depan = thumb.x > wrist.x

            if depan:
                teks = "Tangan Depan (Telapak)"
                warna = (0, 255, 0)
            else:
                teks = "Tangan Belakang (Punggung)"
                warna = (0, 0, 255)

            cv2.putText(img, teks, (50, 50),
                        cv2.FONT_HERSHEY_PLAIN, 3, warna, 3)

    cv2.imshow("webcam", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
