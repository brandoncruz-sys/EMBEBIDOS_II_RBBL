cantidad = int(input("Ingrese cuantos numeros desea sumar: "))
suma = 0
contador = 0
while contador < cantidad:
    numero = int(input("Ingrese un numero: "))
    suma = suma + numero
    contador = contador + 1
print("La suma es:")
print(suma)
