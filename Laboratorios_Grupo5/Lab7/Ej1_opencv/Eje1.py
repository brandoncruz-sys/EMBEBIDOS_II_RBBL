import cv2

rojo = cv2.imread("colors/rojo.jpeg")
verde = cv2.imread("colors/verde.jpeg")
azul = cv2.imread("colors/azul.jpeg")

print("Rojo:", rojo[0, 0])
print("Verde:", verde[0, 0])
print("Azul:", azul[0, 0])