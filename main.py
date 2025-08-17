import cv2
from cvzone.HandTrackingModule import HandDetector

cap = cv2.VideoCapture(0)
cap.set(3, 1200)
cap.set(4, 720)
detector = HandDetector(detectionCon=1)

class Button():
    def __init__(self, pos, text, size=[100,100]):
        self.pos= pos
        self.text=text
        self.size=size

    def draw(self, img):

        x, y=self.pos
        w,h=self.size

        cv2.rectangle(img, self.pos, (x+w, y+h), (255, 0, 255), cv2.FILLED)
        cv2.putText(img, self.text, (self.pos[0]+25, self.pos[1]+25), cv2.FONT_HERSHEY_DUPLEX,
                    3, (255, 255, 255), 5)

        return img

myButton=Button((100,100), "q")
while True:
    success, img = cap.read()
    if not success:
        break

    # Find hands
    img = detector.findHands(img)
    lmList, bboxInfo = detector.findPosition(img)
    img=myButton.draw(img)


    cv2.imshow("Image", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
