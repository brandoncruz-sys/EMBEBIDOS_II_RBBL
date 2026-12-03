import cv2

img = cv2.imread("imagen.jpg")

while True:
    cv2.imshow("Imagen", img)
    key = cv2.waitKey(0)

    if key == 27:
        break

    img = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
    """
    if key == ord("r"):
        img = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

    if key == ord("l"):
        img = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)
    """