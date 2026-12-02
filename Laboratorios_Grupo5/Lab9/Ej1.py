
import cv2

video = cv2.VideoCapture("bouncing.mp4")
mog2 = cv2.createBackgroundSubtractorMOG2(detectShadows=False)
knn = cv2.createBackgroundSubtractorKNN(detectShadows=False)

while True:
    ret, frame = video.read()

    if not ret:
        break

    #MOG2
    resultado_mog2 = mog2.apply(frame)

    #KNN
    resultado_knn = knn.apply(frame)

    cv2.imshow("Video original", frame)
    cv2.imshow("MOG2", resultado_mog2)
    cv2.imshow("KNN", resultado_knn)

    if cv2.waitKey(40) == 27:
        break

video.release()
cv2.destroyAllWindows()
