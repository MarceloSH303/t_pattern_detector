# Clasificación de Patrones - Letra T

## Descripción del proyecto y Objetivo

A traves de la plactica y construcción de un sistema interactivo de reconocimiento de patrones desarrollado en Python y Streamlit,
se analizan mini-imágenes binarias de 3x3 para determinar qué tan similares son a una letra T, con el fin de comprender de manera intuitiva cómo una máquina puede reconocer patrones ajustando valores numéricos llamados pesos.

---

## Tecnologías utilizadas

- Python
- Streamlit

---

## Funcionamiento del sistema

Cada una de las imagenes son representadas como una matriz binaria.

Ejemplo de letra T:

1 1 1
0 1 0
0 1 0

Cada pixel es multiplicado por un peso:

y = Σ(wixi)

Donde:

- xi representa el pixel
- wi representa el peso
- y representa el puntaje total

De esta manera la máquina suma todos los resultados y compara el puntaje con un threshold para decidir si la imagen se parece o no a una letra T.

---

## Características principales

- Imágenes binarias 3x3
- Pesos ajustables manualmente
- Threshold configurable
- Clasificación automática
- Visualización interactiva
- Explicación matemática del cálculo

---

