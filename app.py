import streamlit as st
import time
from controller import AttendanceManager

# --- CONFIGURACIÓN DE PÁGINA ---
st.set_page_config(
    page_title="SHEPHERD",
    page_icon="🐑",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# --- INICIALIZAR CONTROLADOR ---
if 'controller' not in st.session_state:
    st.session_state.controller = AttendanceManager()

# --- ESTILOS CSS PERSONALIZADOS (High Fidelity) ---
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
        background-color: #FFFFFF; /* Fondo blanco limpio */
        color: #333;
    }

    /* Ocultar elementos default */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* --- HEADER & SEARCH --- */
    .header-container {
        padding-top: 20px;
        padding-bottom: 20px;
        text-align: center;
    }
    
    /* Input de búsqueda estilo 'Pill' gris */
    .stTextInput > div > div > input {
        background-color: #F3F4F6;
        border: none;
        border-radius: 30px; /* Pill shape */
        padding: 12px 20px;
        font-size: 16px;
        color: #333;
    }
    .stTextInput > div > div > input:focus {
        background-color: #FFFFFF;
        box-shadow: 0 0 0 2px #E0E0E0;
        color: #333;
    }

    /* --- LOGO AREA --- */
    .logo-container {
        display: flex;
        justify-content: center;
        margin: 40px 0;
    }
    
    /* --- BOTONES DE ACCIÓN (Pill Shaped) --- */
    .stButton > button {
        width: 100%;
        height: 70px; /* Más altos */
        border-radius: 35px; /* Pill shape completo */
        border: none;
        color: white;
        font-weight: 600;
        font-size: 18px;
        display: flex;
        align-items: center;
        justify-content: center; /* Centrado por limitación de Streamlit */
        gap: 10px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        transition: transform 0.1s;
        margin-bottom: 10px;
    }

    .stButton > button:active {
        transform: scale(0.98);
    }

    /* Columna 1: ASISTIÓ (Verde #00C853) */
    div[data-testid="column"]:nth-of-type(1) .stButton > button {
        background-color: #00C853;
    }
    div[data-testid="column"]:nth-of-type(1) .stButton > button:hover {
        background-color: #00E676;
        box-shadow: 0 8px 20px rgba(0, 200, 83, 0.3);
    }

    /* Columna 2: JUSTIFICADA (Amarillo #FFD600) */
    div[data-testid="column"]:nth-of-type(2) .stButton > button {
        background-color: #FFC107; /* Un poco más cálido que el puro amarillo */
        color: white;
    }
    div[data-testid="column"]:nth-of-type(2) .stButton > button:hover {
        background-color: #FFCA28;
        box-shadow: 0 8px 20px rgba(255, 193, 7, 0.3);
    }

    /* Columna 3: FALTA (Azul #2962FF) */
    div[data-testid="column"]:nth-of-type(3) .stButton > button {
        background-color: #2962FF;
    }
    div[data-testid="column"]:nth-of-type(3) .stButton > button:hover {
        background-color: #448AFF;
        box-shadow: 0 8px 20px rgba(41, 98, 255, 0.3);
    }

    /* --- BOTTOM NAVIGATION --- */
    .bottom-nav {
        position: fixed;
        bottom: 0;
        left: 0;
        width: 100%;
        background-color: white;
        border-top: 1px solid #EEE;
        display: flex;
        justify-content: space-around;
        padding: 15px 0 25px 0;
        z-index: 999;
    }
    .nav-item {
        text-align: center;
        color: #999;
        font-size: 10px;
        cursor: pointer;
    }
    .nav-item.active {
        color: #2962FF;
    }
    .nav-icon {
        font-size: 24px;
        margin-bottom: 4px;
        display: block;
    }
    
    /* Ajuste para que el contenido no quede tapado por el nav */
    .block-container {
        padding-bottom: 100px;
    }

    /* --- TARJETA DE USUARIO MINIMALISTA --- */
    .user-card-minimal {
        text-align: center;
        padding: 20px;
        background: #F8F9FA;
        border-radius: 20px;
        margin-bottom: 20px;
    }
    .user-card-minimal h2 {
        margin: 0;
        font-size: 1.5rem;
        color: #333;
    }
    .user-card-minimal p {
        color: #666;
        margin: 5px 0 0 0;
    }

    </style>
""", unsafe_allow_html=True)

# --- HEADER ---
# st.markdown("<h1 style='text-align: center; color: #333; margin-bottom: 10px;'>🐑 SHEPHERD</h1>", unsafe_allow_html=True)
# El mockup no tiene título grande, solo la barra de búsqueda arriba.

# --- 1. BÚSQUEDA (Top) ---
if 'search_query' not in st.session_state:
    st.session_state.search_query = ""

def clear_search():
    st.session_state.search_query = ""
    st.session_state.selected_sheep = None
    if 'search_input' in st.session_state:
        st.session_state.search_input = ""

busqueda = st.text_input("Buscar", value=st.session_state.search_query, placeholder="🔍 Buscar oveja...", label_visibility="collapsed", key="search_input")

# --- 2. LOGO / AVATAR AREA ---
# SVG Geométrico de Oveja (Simulado)
sheep_logo_svg = """
<svg width="150" height="150" viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg">
  <path d="M60,80 Q50,60 70,50 L100,50 L130,50 Q150,60 140,80 L160,90 Q170,110 150,120 L130,140 Q100,160 70,140 L50,120 Q30,110 40,90 Z" 
        fill="none" stroke="#000" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="70" cy="50" r="6" fill="#000"/>
  <circle cx="100" cy="50" r="6" fill="#000"/>
  <circle cx="130" cy="50" r="6" fill="#000"/>
  <circle cx="160" cy="90" r="6" fill="#000"/>
  <circle cx="130" cy="140" r="6" fill="#000"/>
  <circle cx="70" cy="140" r="6" fill="#000"/>
  <circle cx="40" cy="90" r="6" fill="#000"/>
</svg>
"""

if not st.session_state.get('selected_sheep'):
    st.markdown(f"<div class='logo-container'>{sheep_logo_svg}</div>", unsafe_allow_html=True)

# --- LÓGICA DE SELECCIÓN ---
if busqueda:
    results = st.session_state.controller.search_sheep(busqueda)
    
    if len(results) == 1:
        st.session_state.selected_sheep = results[0]
    elif len(results) > 1:
        st.info(f"Encontrados {len(results)} resultados:")
        for sheep in results:
            if st.button(f"👤 {sheep.nombre}", key=f"sel_{sheep.id}"):
                st.session_state.selected_sheep = sheep
                st.rerun()
    else:
        # Si no hay resultados, mostramos el logo y mensaje
        pass

# --- 3. ÁREA DE ACCIÓN ---
if st.session_state.get('selected_sheep'):
    sheep = st.session_state.selected_sheep
    
    # Tarjeta Minimalista (Nombre Grande)
    st.markdown(f"""
        <div class="user-card-minimal">
            <p style="font-size: 0.9rem; text-transform: uppercase; letter-spacing: 1px;">Registrando para:</p>
            <h2>{sheep.nombre}</h2>
        </div>
    """, unsafe_allow_html=True)

    # Botones Verticales (Pill Shaped)
    # Usamos columnas para simular el stack vertical con espaciado si fuera necesario, 
    # pero st.button ocupa el ancho de la columna.
    # El mockup muestra botones anchos uno debajo del otro.
    
    # Botón Verde
    if st.button("✔   Asistió"):
        if st.session_state.controller.check_in(sheep.id, sheep.nombre, "Servicio Dominical"): # Evento hardcoded por ahora o tomar de contexto
            st.toast(f"Asistencia registrada", icon="✅")
            time.sleep(0.5)
            clear_search()
            st.rerun()
            
    # Botón Amarillo
    if st.button("=   Justificada"):
        if st.session_state.controller.register_absence(sheep.id, sheep.nombre, "Servicio Dominical", justificacion="General"):
            st.toast(f"Justificación guardada", icon="⚠️")
            time.sleep(0.5)
            clear_search()
            st.rerun()
            
    # Botón Azul
    if st.button("+   Falta"):
        if st.session_state.controller.register_absence(sheep.id, sheep.nombre, "Servicio Dominical"):
            st.toast(f"Falta registrada", icon="❌")
            time.sleep(0.5)
            clear_search()
            st.rerun()

else:
    st.markdown("<p style='text-align: center; color: #999; margin-top: 20px;'>Busca y selecciona un miembro para registrar</p>", unsafe_allow_html=True)

# --- BOTTOM NAVIGATION ---
st.markdown("""
    <div class="bottom-nav">
        <div class="nav-item active">
            <span class="nav-icon">🏠</span>
            Inicio
        </div>
        <div class="nav-item">
            <span class="nav-icon">👥</span>
            Miembros
        </div>
        <div class="nav-item">
            <span class="nav-icon">📊</span>
            Reportes
        </div>
        <div class="nav-item">
            <span class="nav-icon">⚙️</span>
            Ajustes
        </div>
    </div>
""", unsafe_allow_html=True)