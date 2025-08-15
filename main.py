import cv2
from cvzone.HandTrackingModule import HandDetector

cap = cv2.VideoCapture(0)
cap.set(3, 1200)
cap.set(4, 720)

detector = HandDetector(detectionCon=1)


while True:
    success, img = cap.read()
    if not success:
        break

    # Find hands
    img = detector.findHands(img)
    lmList, bboxInfo = detector.findPosition(img)


    cv2.imshow("Image", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
