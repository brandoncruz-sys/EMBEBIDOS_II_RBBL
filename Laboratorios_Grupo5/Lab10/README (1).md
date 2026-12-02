# Laboratorio 10 - Embedded Artificial Intelligence

**Materia:** Sistemas Embebidos II  
**Gestión:** 2026

En este laboratorio se implementan redes neuronales artificiales, clustering y redes neuronales convolucionales utilizando Python en Google Colab. También se plantea el control de un motor y un LED mediante una Raspberry Pi y una Raspberry Pi Pico 2 W.

## Google Colab

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/18IdHVIForHuEEoKvii7cWlKrBbIxvyKN?usp=sharing)

[Abrir el notebook en Google Colab](https://colab.research.google.com/drive/18IdHVIForHuEEoKvii7cWlKrBbIxvyKN?usp=sharing)

## Cómo ejecutar el notebook

1. Abrir `Lab10EMB.ipynb` en Google Colab.
2. Subir `Clustering.csv` al entorno cuando lo solicite el ejercicio 6.
3. Ejecutar las celdas en orden, desde el ejercicio 1 hasta el ejercicio 8.
4. Para el ejercicio 7 se puede utilizar GPU para acelerar el entrenamiento.
5. El ejercicio 9 requiere ejecutar los programas en la Raspberry Pi y la Pico 2 W, fuera de Colab.

## Ejercicios

| Ejercicio | Descripción |
|---|---|
| 1 | ANN para aproximar la ecuación Y = 3X + 2. |
| 2 | Comparación de capas, neuronas y funciones de activación. |
| 3 | Creación y lectura de un archivo Excel con Pandas. |
| 5 | Agrupamiento de clientes mediante K-Means y escalamiento. |
| 6 | Clustering, método del codo y PCA. |
| 7 | Entrenamiento de una CNN con MNIST. |
| 8 | Predicciones con el modelo CNN entrenado. |
| 9 | Control de un LED y un motor mediante Raspberry Pi y Pico 2 W. |

El ejercicio 4 no aparece en el enunciado original.

## Archivos necesarios

| Archivo | Uso |
|---|---|
| `Lab10EMB.ipynb` | Notebook principal con los ejercicios. |
| `Estudiantes.xlsx` | Se genera automáticamente en el ejercicio 3. |
| `Clustering.csv` | Dataset necesario para el ejercicio 6. |
| `modelo_mnist.keras` | Se genera en el ejercicio 7 y se utiliza en los ejercicios 8 y 9. |
| `raspberry.py` | Programa de inferencia y comunicación serial del ejercicio 9. |
| `main.py` | Programa MicroPython para la Raspberry Pi Pico 2 W. |

MNIST se descarga automáticamente desde Keras. `Jugadores.xlsx` es material complementario y no es necesario para ejecutar los ejercicios indicados.

## Ejercicio 9

Copiar `raspberry.py` y `modelo_mnist.keras` a la Raspberry Pi, instalar TensorFlow/Keras y PySerial en un entorno compatible, y guardar `main.py` en la Pico 2 W con MicroPython. Conectar ambas placas mediante USB y comprobar el puerto serial antes de ejecutar `raspberry.py`.

- Número 2: encender el LED.
- Número 9: activar el motor durante un segundo.
- Número 3: apagar ambos dispositivos.

La Pico 2 W reemplaza a la TIVA del enunciado. El motor requiere un driver adecuado. La implementación física queda pendiente de verificación.
