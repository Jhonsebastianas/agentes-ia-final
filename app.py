import streamlit as st
from agente_logica import AgenteReactivoSimple, AgenteConMemoria

# Configuración de la página
st.set_page_config(
    page_title="Asistente de Hábitos Saludables",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Estilos CSS personalizados
st.markdown("""
    <style>
    .main {
        background-color: #f0f2f6;
    }
    .stButton>button {
        width: 100%;
        border-radius: 10px;
        height: 3em;
        background-color: #4CAF50;
        color: white;
    }
    .stTextInput>div>div>input {
        border-radius: 10px;
    }
    .big-font {
        font-size: 20px !important;
        font-weight: bold;
    }
    .card {
        background-color: black;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin-bottom: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

# Inicialización de estado de sesión
if 'agente_memoria' not in st.session_state:
    st.session_state.agente_memoria = AgenteConMemoria()
if 'historial' not in st.session_state:
    st.session_state.historial = []

# Título y Descripción
st.title("🌿 Asistente de Hábitos Saludables")
st.markdown("### Tu compañero inteligente para una vida mejor")

# Sidebar para navegación
st.sidebar.header("Modo del Agente")
modo = st.sidebar.radio(
    "Selecciona el tipo de asistencia:",
    ["Consejo Rápido (Reactivo)", "Seguimiento de Hábitos (Memoria)"]
)

st.sidebar.markdown("---")
st.sidebar.info(
    "**Estudiantes:**\n"
    "- Breyner Andres Taborda Agudelo\n"
    "- Jhon Sebastian Agudelo Sierra"
)

# --- MODO 1: AGENTE REACTIVO SIMPLE ---
if modo == "Consejo Rápido (Reactivo)":
    st.header("Consejos Instantáneos")
    st.markdown("""
    <div class='card'>
        Este agente reacciona inmediatamente a lo que sientes. 
        Prueba escribiendo: <b>"tengo sueño"</b>, <b>"tengo hambre"</b>, o <b>"estoy estresado"</b>.
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([2, 1])
    
    with col1:
        percepcion_usuario = st.text_input("¿Cómo te sientes ahora?", placeholder="Ej: Tengo sed...")
        
        if st.button("Obtener Consejo"):
            if percepcion_usuario:
                agente = AgenteReactivoSimple()
                respuesta = agente.actuar(percepcion_usuario)
                st.success(f"🤖 **El Asistente dice:** {respuesta}")
            else:
                st.warning("Por favor escribe algo para poder ayudarte.")

    with col2:
        st.markdown("### 💡 Ejemplos:")
        st.markdown("- *Tengo sueño*")
        st.markdown("- *Me duele la espalda*")
        st.markdown("- *Quiero comer dulce*")
        st.markdown("- *Estoy aburrido*")

# --- MODO 2: AGENTE CON MEMORIA ---
elif modo == "Seguimiento de Hábitos (Memoria)":
    st.header("Seguimiento Inteligente")
    st.markdown("""
    <div class='card'>
        Este agente recuerda lo que has hecho recientemente para darte consejos más profundos.
        Intenta registrar varias comidas o actividades seguidas.
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("Registrar Actividad")
        # Botones rápidos para simular entradas comunes
        opcion = st.selectbox(
            "Selecciona una actividad o comida:",
            ["", "Agua", "Ensalada", "Fruta", "Hamburguesa", "Pizza", "Gaseosa", "Correr", "Gimnasio", "Nada (Sedentario)"]
        )
        
        if st.button("Registrar en Memoria"):
            if opcion:
                st.session_state.agente_memoria.percibir(opcion)
                st.session_state.historial.append(opcion)
                st.toast(f"Registrado: {opcion}", icon="✅")
            else:
                st.warning("Selecciona una opción.")

        if st.button("Reiniciar Memoria", type="secondary"):
            st.session_state.agente_memoria.reiniciar_memoria()
            st.session_state.historial = []
            st.rerun()

    with col2:
        st.subheader("Análisis del Agente")
        consejo_memoria = st.session_state.agente_memoria.actuar()
        
        st.info(f"🤖 **Análisis:** {consejo_memoria}")
        
        st.markdown("#### 📜 Historial Reciente:")
        if st.session_state.historial:
            for i, item in enumerate(reversed(st.session_state.historial[-5:])):
                st.text(f"{len(st.session_state.historial)-i}. {item}")
        else:
            st.caption("No hay registros aún.")

# Footer
st.markdown("---")
st.markdown("<center>Desarrollado con ❤️ por Breyner y Jhon</center>", unsafe_allow_html=True)
