# =========================================
# IMPORTAR STREAMLIT
# =========================================
import streamlit as st

# =========================================
# TÍTULO DE LA APLICACIÓN
# =========================================
st.title("Máquina de Clasificación de Patrones Binarios")

st.write(
    "Sistema interactivo de clasificación de patrones que utiliza "
    "matrices binarias, pesos ajustables y un umbral de decisión para "
    "determinar automáticamente si una imagen corresponde o no a una letra T."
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
# SIDEBAR: PARÁMETROS DEL CLASIFICADOR
# =========================================
st.sidebar.title("Parámetros del Clasificador")

w1 = st.sidebar.slider("Peso 1 (Fila 1, Col 1)", -5, 5, 2)
w2 = st.sidebar.slider("Peso 2 (Fila 1, Col 2)", -5, 5, 2)
w3 = st.sidebar.slider("Peso 3 (Fila 1, Col 3)", -5, 5, 2)

w4 = st.sidebar.slider("Peso 4 (Fila 2, Col 1)", -5, 5, -1)
w5 = st.sidebar.slider("Peso 5 (Fila 2, Col 2)", -5, 5, 3)
w6 = st.sidebar.slider("Peso 6 (Fila 2, Col 3)", -5, 5, -1)

w7 = st.sidebar.slider("Peso 7 (Fila 3, Col 1)", -5, 5, -1)
w8 = st.sidebar.slider("Peso 8 (Fila 3, Col 2)", -5, 5, 3)
w9 = st.sidebar.slider("Peso 9 (Fila 3, Col 3)", -5, 5, -1)

threshold = st.sidebar.slider("Umbral (Threshold)", -10, 20, 8)

# =========================================
# MATRIZ DE PESOS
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
# FUNCIONES
# =========================================
def calcular_puntaje(imagen, pesos):
    total = 0

    for i in range(3):
        for j in range(3):
            total += imagen[i][j] * pesos[i][j]

    return total


def clasificar(score, threshold):

    if score > threshold:
        return "Es una T"
    else:
        return "No es una T"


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


# =========================================
# CLASIFICACIÓN DE LA IMAGEN ACTUAL
# =========================================
puntaje = calcular_puntaje(imagen_actual, pesos)

decision = clasificar(puntaje, threshold)

# =========================================
# INTERFAZ PRINCIPAL
# =========================================
col1, col2 = st.columns(2)

with col1:

    st.subheader("Visualización del Patrón")

    mostrar_imagen(imagen_actual)

    st.subheader("Resultado de la Clasificación")

    st.write(f"**Puntaje:** {puntaje}")
    st.write(f"**Umbral:** {threshold}")
    st.write(f"**Decisión:** {decision}")

    if decision == "Es una T":
        st.success("Resultado de clasificación: Es una T")
    else:
        st.error("Resultado de clasificación: No es una T")

with col2:

    st.subheader("Configuración en Vivo")

    st.write("Matriz de pesos actual:")

    matriz_visual = ""

    for fila in pesos:
        matriz_visual += f"[ {fila[0]:>2}  {fila[1]:>2}  {fila[2]:>2} ]\n"

    st.code(matriz_visual)

    st.write(f"**Umbral configurado:** {threshold}")

# =========================================
# DESGLOSE MATEMÁTICO
# =========================================
with st.expander("Ver desglose matemático del cálculo"):
    mostrar_calculo(imagen_actual, pesos)

# =========================================
# EVALUACIÓN GLOBAL DEL CLASIFICADOR
# =========================================
st.write("---")
st.subheader("Evaluación Global del Clasificador")

correctos = 0
total = 0

for nombre, imagen in imagenes.items():

    puntaje_ejemplo = calcular_puntaje(imagen, pesos)

    decision_ejemplo = clasificar(
        puntaje_ejemplo,
        threshold
    )

    if nombre.startswith("T"):
        respuesta_correcta = "Es una T"
    else:
        respuesta_correcta = "No es una T"

    if decision_ejemplo == respuesta_correcta:
        resultado = "Correcto"
        correctos += 1
    else:
        resultado = "Error"

    total += 1

    st.write(
        f"**{nombre}** | "
        f"Puntaje: {puntaje_ejemplo} | "
        f"Decisión: {decision_ejemplo} | "
        f"{resultado}"
    )

# =========================================
# CÁLCULO DE PRECISIÓN
# =========================================
precision = (correctos / total) * 100

st.write("---")
st.write(f"**Clasificaciones correctas:** {correctos}/{total}")
st.write(f"**Precisión:** {precision:.2f}%")

# =========================================
# EXPLICACIÓN CONCEPTUAL
# =========================================
st.write("---")
st.subheader("Explicación conceptual")

st.write("""
Esta aplicación implementa una máquina de clasificación construida manualmente utilizando Python y matrices binarias de 3x3.

Cada una de las imágenes están formadas por valores binarios (0 y 1). Para calcular su puntaje, cada posición de la imagen se multiplica por un peso definido por el usuario. La suma de todos estos productos genera un puntaje total.

Despues, el puntaje es comparado con el umbral de decisión. Si el puntaje supera el umbral, la máquina clasifica la imagen como una letra T; de lo contrario, la clasifica como No es una T.

La aplicación permite modificar pesos y umbral en tiempo real, evaluar ejemplos positivos y negativos, detectar errores de clasificación y medir la precisión obtenida por el clasificador.

Este ejercicio muestra de forma práctica cómo una máquina puede tomar decisiones utilizando únicamente operaciones matemáticas básicas y reglas de clasificación.
""")

# =========================================
# REFLEXIÓN CONCEPTUAL
# =========================================

st.write("---")
st.subheader("Reflexión conceptual")

st.markdown("""
### ¿Fue posible encontrar una configuración perfecta?

Sí. Mediante el ajuste de los pesos y del umbral es posible encontrar una configuración que clasifique correctamente todos los ejemplos de prueba utilizados en la aplicación, alcanzando una precisión del 100%. Sin embargo, esto no garantiza que el sistema funcione perfectamente con imágenes nuevas o diferentes a las utilizadas durante las pruebas.

### ¿Qué limitaciones encontraste?

La principal limitación es que los pesos son configurados manualmente por el usuario. Además, el sistema trabaja únicamente con imágenes binarias de tamaño 3x3, por lo que tiene una capacidad muy limitada para reconocer patrones más complejos o variaciones significativas de una letra T.

### ¿Existen imágenes difíciles de clasificar?

Sí. Algunas imágenes pueden compartir características tanto de una letra T como de otros patrones. Cuando esto ocurre, pequeñas modificaciones en los pesos o en el umbral pueden cambiar completamente la decisión del clasificador, generando errores de clasificación.

### ¿Qué relación encuentras entre esta actividad y la pregunta “¿Cómo aprenden las máquinas?”?

Este proyecto me permitió comprender que una máquina puede tomar decisiones utilizando valores numéricos. En este caso, los pesos representan la importancia de cada posición de la imagen. Aunque los pesos fueron ajustados manualmente, el ejercicio ayuda a entender la base de cómo los sistemas de aprendizaje automático utilizan datos y parámetros para reconocer patrones y mejorar sus resultados.

### ¿Qué diferencias encuentras entre este sistema y la forma en que un ser humano reconoce patrones?

Un ser humano puede reconocer una letra T incluso cuando cambia su tamaño, forma o apariencia. En cambio, este clasificador depende estrictamente de los pesos definidos y de la posición exacta de los píxeles. Las personas utilizan experiencia, contexto e interpretación visual, mientras que la máquina únicamente realiza operaciones matemáticas para tomar una decisión.
""")