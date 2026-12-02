import cv2

img = cv2.imread("imagen.jpg")

opcion = input("Elija: ")

if opcion == "original":
    img_nueva = img
    print("El tamaño selecciando es: ",img_nueva.shape)
elif opcion == "pequeño":
    img_nueva = cv2.resize(img, (300, 300))
    print("El tamaño selecciando es: ",img_nueva.shape)
elif opcion == "mediano":
    img_nueva = cv2.resize(img, (600, 600))
    print("El tamaño selecciando es: ",img_nueva.shape)
elif opcion == "grande":
    img_nueva = cv2.resize(img, (1000, 1000))
    print("El tamaño selecciando es: ",img_nueva.shape)

cv2.imshow("imagen", img_nueva)
cv2.waitKey(0)