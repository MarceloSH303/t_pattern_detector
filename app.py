# =========================================
# IMPORTAR STREAMLIT
# =========================================
import streamlit as st

# =========================================
# TÍTULO DE LA APLICACIÓN
# =========================================
st.title("Clasificación de Patrones: Letra T")
st.write(
    "Sistema interactivo de reconocimiento de patrones "
    "utilizando matrices binarias y pesos ajustables."
)

# =========================================
# IMÁGENES POSITIVAS
# =========================================
T1 = [
    [1, 1, 1],
    [0, 1, 0],
    [0, 1, 0]
]

T2 = [
    [1, 1, 1],
    [1, 1, 0],
    [0, 1, 0]
]

T3 = [
    [1, 1, 1],
    [0, 1, 0],
    [1, 1, 1]
]

# =========================================
# IMÁGENES NEGATIVAS
# =========================================
NO_T1 = [
    [0, 1, 0],
    [1, 1, 1],
    [0, 1, 0]
]

NO_T2 = [
    [1, 0, 1],
    [1, 1, 1],
    [1, 0, 1]
]

NO_T3 = [
    [1, 1, 0],
    [1, 0, 0],
    [1, 1, 1]
]

# =========================================
# DICCIONARIO DE IMÁGENES
# =========================================
imagenes = {
    "T1": T1,
    "T2": T2,
    "T3": T3,
    "NO_T1": NO_T1,
    "NO_T2": NO_T2,
    "NO_T3": NO_T3
}

# =========================================
# SIDEBAR: SLIDERS DE PESOS Y THRESHOLD
# =========================================
st.sidebar.title("Configuración de Pesos")

w1 = st.sidebar.slider("Peso 1 (Fila 1, Col 1)", -5, 5, 2)
w2 = st.sidebar.slider("Peso 2 (Fila 1, Col 2)", -5, 5, 2)
w3 = st.sidebar.slider("Peso 3 (Fila 1, Col 3)", -5, 5, 2)

w4 = st.sidebar.slider("Peso 4 (Fila 2, Col 1)", -5, 5, -1)
w5 = st.sidebar.slider("Peso 5 (Fila 2, Col 2)", -5, 5, 3)
w6 = st.sidebar.slider("Peso 6 (Fila 2, Col 3)", -5, 5, -1)

w7 = st.sidebar.slider("Peso 7 (Fila 3, Col 1)", -5, 5, -1)
w8 = st.sidebar.slider("Peso 8 (Fila 3, Col 2)", -5, 5, 3)
w9 = st.sidebar.slider("Peso 9 (Fila 3, Col 3)", -5, 5, -1)

threshold = st.sidebar.slider("Threshold (Umbral)", -10, 20, 8)

# =========================================
# MATRIZ DE PESOS (¡Sincronizada en tiempo real!)
# =========================================
pesos = [
    [w1, w2, w3],
    [w4, w5, w6],
    [w7, w8, w9]
]

# =========================================
# SELECCIÓN DE IMAGEN
# =========================================
seleccion = st.selectbox(
    "Selecciona una imagen para evaluar:",
    list(imagenes.keys())
)
imagen_actual = imagenes[seleccion]

# =========================================
# FUNCIONES AUXILIARES
# =========================================
def calcular_puntaje(imagen, pesos):
    total = 0
    for i in range(3):
        for j in range(3):
            total += imagen[i][j] * pesos[i][j]
    return total

def mostrar_imagen(imagen):
    dibujo = ""
    for fila in imagen:
        for pixel in fila:
            dibujo += "⬛ " if pixel == 1 else "⬜ "
        dibujo += "\n"
    st.code(dibujo)

def mostrar_calculo(imagen, pesos):
    operaciones = []
    total = 0
    for i in range(3):
        for j in range(3):
            pixel = imagen[i][j]
            peso = pesos[i][j]
            resultado = pixel * peso
            total += resultado
            operaciones.append(f"({pixel} × {peso})")
    
    expresion = " + ".join(operaciones)
    st.write("Cálculo realizado posición por posición ($\sum w_i x_i$):")
    st.write(expresion)
    st.write(f"**Resultado de la suma:** {total}")

# Procesar puntaje actual
puntaje = calcular_puntaje(imagen_actual, pesos)

# =========================================
# INTERFAZ DE USUARIO: COLUMNAS PRINCIPALES
# =========================================
col1, col2 = st.columns(2)

with col1:
    st.subheader("Visualización del Patrón")
    mostrar_imagen(imagen_actual)
    
    st.subheader("Interpretación")
    if puntaje >= threshold + 5:
        st.success(f"Patrón MUY similar a una letra T (Puntaje: {puntaje})")
    elif puntaje >= threshold:
        st.warning(f"Patrón parcialmente similar a una T (Puntaje: {puntaje})")
    else:
        st.error(f"Patrón diferente a la letra T (Puntaje: {puntaje})")

with col2:
    st.subheader("Configuración en Vivo")
    st.write("Matriz de pesos actual:")
    
    # Renderizado en bloque limpio evitando formato de árbol JSON
    matriz_visual = ""
    for fila in pesos:
        matriz_visual += f"[ {fila[0]:>2}  {fila[1]:>2}  {fila[2]:>2} ]\n"
    st.code(matriz_visual)
    
    st.write(f"**Threshold configurado (Umbral):** {threshold}")

# Contenedor colapsable para las matemáticas detalladas
with st.expander("Ver desglose matemático del cálculo"):
    mostrar_calculo(imagen_actual, pesos)

# =========================================
# EXPLICACIÓN CONCEPTUAL
# =========================================
st.write("---")
st.subheader("Explicación conceptual")
st.write("""
Este sistema representa imágenes como matrices binarias. 
Cada pixel de la imagen es multiplicado por un peso específico y luego todos los resultados son sumados para obtener un puntaje final.

Los pesos permiten darle más importancia a ciertas regiones de la imagen. Cuando el puntaje total supera el *threshold*, la máquina interpreta que el patrón pertenece a la categoría entrenada (letra T).

Este proyecto demuestra cómo una máquina puede tomar decisiones de clasificación ajustando únicamente parámetros numéricos.
""")