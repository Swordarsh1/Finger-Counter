import cv2 
import mediapipe as mp 
import hand_gestures_module as hgm
import math

img0 = cv2.imread("0f.png")
img1 = cv2.imread("1f.png")
img2 = cv2.imread("2f.png")
img3 = cv2.imread("3f.png")
img4 = cv2.imread("4f.png")
img5 = cv2.imread("5f.png")

img0 = cv2.resize(img0, (250, 250))
img1 = cv2.resize(img1, (250, 250))
img2 = cv2.resize(img2, (250, 250))
img3 = cv2.resize(img3, (250, 250))
img4 = cv2.resize(img4, (250, 250))
img5 = cv2.resize(img5, (250, 250))


def place_image(background, overlay, x=10, y=10):
    h, w = overlay.shape[:2]
    background[y:y+h, x:x+w] = overlay


cap = cv2.VideoCapture(1)
gestures = hgm.HandDetector()

while True:

    ret, frame = cap.read()
    if not ret:
        break

    img, handnum = gestures.findHands(frame , True)
    xshape, yshape, z = img.shape


    x4 = x8 = x12 = x16 = x20 = x0 = x9 = None
    y4 = y8 = y12 = y16 = y20 = y0 = y9 = None

    for hand in handnum:
        for id, x, y in hand:
            if id == 8: x8, y8 = x, y
            if id == 12: x12, y12 = x, y
            if id == 16: x16, y16 = x, y
            if id == 20: x20, y20 = x, y
            if id == 4: x4,  y4  = x, y
            if id == 0: x0,  y0  = x, y
            if id == 9: x9,  y9  = x, y

        if x4 and x9:
            dist4 = int(math.hypot(x9-x4, y9-y4))
        if x8 and x0:
            dist8 = int(math.hypot(x0-x8, y0-y8))
        if x12 and x0:
            dist12 = int(math.hypot(x0-x12, y0-y12))
        if x16 and x0:
            dist16 = int(math.hypot(x0-x16, y0-y16))
        if x20 and x0:
            dist20 = int(math.hypot(x0-x20, y0-y20))

        if dist4 > 290 and dist20 > 500 and dist16 > 500 and dist12 > 500 and dist8 > 500:
            place_image(img, img5)
            cv2.putText(img, "5 FINGER", (10, 400), cv2.FONT_HERSHEY_SIMPLEX, 3, (0,255,255), 5)

        elif dist20 > 500 and dist16 > 500 and dist12 > 500 and dist8 > 500:
            place_image(img, img4)
            cv2.putText(img, "4 FINGER", (10, 400), cv2.FONT_HERSHEY_SIMPLEX, 3, (0,255,255), 5)

        elif dist16 > 500 and dist12 > 500 and dist8 > 500:
            place_image(img, img3)
            cv2.putText(img, "3 FINGER", (10, 400), cv2.FONT_HERSHEY_SIMPLEX, 3, (0,255,255), 5)

        elif dist12 > 500 and dist8 > 500:
            place_image(img, img2)
            cv2.putText(img, "2 FINGER", (10, 400), cv2.FONT_HERSHEY_SIMPLEX, 3, (0,255,255), 5)

        elif dist8 > 500:
            place_image(img, img1)
            cv2.putText(img, "1 FINGER", (10, 400), cv2.FONT_HERSHEY_SIMPLEX, 3, (0,255,255), 5)
        else :
            place_image(img, img0)
            cv2.putText(img, "0 FINGER", (10, 400), cv2.FONT_HERSHEY_SIMPLEX, 3, (0,255,255), 5)

    cv2.imshow("Finger counter", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
