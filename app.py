import streamlit as st
import random
from streamlit_lottie import st_lottie
import json

# ---------- Configuración de la página ----------
st.set_page_config(page_title="Ecuaciones de Primer Grado", page_icon="🧮")

st.title("🧮 Resuelve la ecuación de primer grado")

# ---------- Función para cargar animación Lottie ----------
def load_lottie_animation(filepath):
    with open(filepath, "r") as f:
        return json.load(f)

# ---------- Generar ecuación aleatoria ----------
def generar_ecuacion():
    a = random.randint(1, 10)
    b = random.randint(-10, 10)
    x = random.randint(-10, 10)
    c = a * x + b
    return f"{a}x + ({b}) = {c}", x

# ---------- Estado de sesión ----------
if "ecuacion" not in st.session_state:
    st.session_state.ecuacion, st.session_state.respuesta_correcta = generar_ecuacion()
    st.session_state.verificado = False

# Mostrar la ecuación
st.write("Resuelve la siguiente ecuación:")
st.latex(st.session_state.ecuacion)

# Entrada del usuario (solo enteros)
respuesta_usuario = st.number_input("Tu respuesta para x (solo enteros):", step=1, format="%d")

# Botón para verificar respuesta
if st.button("Verificar"):
    if int(respuesta_usuario) == st.session_state.respuesta_correcta:
        st.success("✅ ¡Correcto! Bien hecho.")
        st.session_state.verificado = True
    else:
        st.error("❌ Respuesta incorrecta. Intenta de nuevo.")

# Mostrar animación si la respuesta es correcta
if st.session_state.verificado:
    animacion = load_lottie_animation("assets/balloons.json")
    st_lottie(animacion, speed=1, height=300, key="globos")

# Botón para nueva ecuación
if st.button("Nueva ecuación"):
    st.session_state.ecuacion, st.session_state.respuesta_correcta = generar_ecuacion()
    st.session_state.verificado = False
