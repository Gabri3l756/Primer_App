import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------------------------------------------
# 1. CONFIGURACIÓN INICIAL
# -------------------------------------------------------------------
st.set_page_config(page_title="App de Análisis de Datos", page_icon="🚀", layout="wide")

# -------------------------------------------------------------------
# 2. GENERACIÓN DE DATOS SIMULADOS
# -------------------------------------------------------------------
@st.cache_data
def cargar_datos():
    np.random.seed(42)
    fechas = pd.date_range('2023-01-01', '2023-12-31')
    df = pd.DataFrame({
        'Fecha': fechas,
        'Ventas': np.random.randint(100, 5000, size=len(fechas)),
        'Visitas_Web': np.random.randint(500, 10000, size=len(fechas)),
        'Categoria': np.random.choice(['Tecnología', 'Ropa', 'Hogar'], size=len(fechas))
    })
    return df

df = cargar_datos()

# -------------------------------------------------------------------
# 3. BARRA LATERAL (SIDEBAR) - SOLO FILTROS GLOBALES
# -------------------------------------------------------------------
# Todo lo que tenga "st.sidebar" se irá automáticamente a la izquierda
st.sidebar.image("https://img.icons8.com/color/96/000000/python--v1.png", width=70)
st.sidebar.header("⚙️ Filtros Globales")
st.sidebar.write("Estos filtros actualizan toda la aplicación.")

# Creamos los widgets en la barra lateral
categoria = st.sidebar.selectbox("Filtrar por Categoría:", ["Todas"] + list(df['Categoria'].unique()))
ventas_min = st.sidebar.slider("Ventas Mínimas ($):", 0, 5000, 1000, step=100)

st.sidebar.markdown("---")
st.sidebar.success("💡 App desarrollada para la Masterclass.")

# Lógica de filtrado (se ejecuta para todo el script)
df_filtrado = df.copy()
if categoria != "Todas":
    df_filtrado = df_filtrado[df_filtrado['Categoria'] == categoria]
df_filtrado = df_filtrado[df_filtrado['Ventas'] >= ventas_min]

# -------------------------------------------------------------------
# 4. ÁREA PRINCIPAL Y NAVEGACIÓN SUPERIOR (TABS)
# -------------------------------------------------------------------
st.title("🚀 Plataforma de Análisis Comercial")

# ¡Aquí ocurre la magia de la navegación superior!
tab_dashboard, tab_eda, tab_curso = st.tabs([
    "📊 Dashboard Ejecutivo", 
    "🔍 Análisis Exploratorio (EDA)", 
    "🎓 Domina Data Science"
])

# --- CONTENIDO DE LA PESTAÑA 1: DASHBOARD ---
with tab_dashboard:
    st.markdown("### Resumen de Rendimiento")
    
    # KPIs
    kpi1, kpi2, kpi3 = st.columns(3)
        # Streamlit crea 3 cajas del mismo tamaño (cada una ocupa el 33.3% del ancho de la pantalla).
    kpi1.metric("Total Ventas", f"${df_filtrado['Ventas'].sum():,}")
    kpi2.metric("Promedio Diario", f"${int(df_filtrado['Ventas'].mean()):,}")
    kpi3.metric("Días Operativos", len(df_filtrado))

    st.divider()

    # Gráfico y Tabla lado a lado
    col_grafico, col_tabla = st.columns([2, 1])
            # El resultado: Streamlit suma los números de la lista (2 + 1 = 3 partes en total). 
            # Luego, le asigna 2 partes (el 66% del espacio) a la primera variable (col_grafico) y 1 parte (el 33% del espacio) a la segunda variable (col_tabla).
    with col_grafico:
        st.markdown("#### Tendencia de Ventas (Serie de Tiempo)")
        st.line_chart(df_filtrado.set_index('Fecha')[['Ventas']])
    with col_tabla:
        st.markdown("#### Últimos Registros")
        st.dataframe(df_filtrado.tail(10)[['Fecha', 'Ventas']], use_container_width=True)

# --- CONTENIDO DE LA PESTAÑA 2: ANÁLISIS EXPLORATORIO ---
# Abrimos la CAJA GRANDE (La pestaña completa)
with tab_eda:
    st.markdown("### 🔍 Análisis Exploratorio Exclusivo")
    st.write("Este filtro no afectará al Dashboard principal, solo a esta vista.")
    
    # ---------------------------------------------------------
    # EL FILTRO LOCAL (Solo vive dentro de esta caja/pestaña)
    # ---------------------------------------------------------
    categoria_local = st.selectbox(
        "Filtrar categoría SOLO para el análisis:", 
        options=df['Categoria'].unique() # Usamos el DataFrame original
    )
    
    # Aplicamos el filtro creando un DataFrame temporal solo para aquí
    df_local = df[df['Categoria'] == categoria_local]

    # ---------------------------------------------------------
    # CAJAS PEQUEÑAS (Columnas dentro de la pestaña)
    # ---------------------------------------------------------
    col1, col2 = st.columns(2)
    
    # Abrimos la CAJA PEQUEÑA 1 (Columna izquierda)
    with col1:
        st.markdown(f"#### Distribución: {categoria_local}")
        # Usamos df_local (el filtrado), no el global
        fig, ax = plt.subplots(figsize=(6, 4))
        sns.histplot(df_local['Ventas'], bins=20, color='teal', ax=ax)
        st.pyplot(fig)

    # Abrimos la CAJA PEQUEÑA 2 (Columna derecha)
    with col2:
        st.markdown(f"#### Tendencia: {categoria_local}")
        # Aquí también usamos el df_local
        st.line_chart(df_local.set_index('Fecha')[['Ventas']])
# with tab_eda:
#     st.markdown("### Descubriendo Patrones con Seaborn y Matplotlib")
#     st.write("El verdadero poder de un analista está en entender la distribución y correlación de los datos.")
    
#     col1, col2 = st.columns(2)
    
#     with col1:
#         st.markdown("#### Distribución de Ventas")
#         fig, ax = plt.subplots(figsize=(6, 4))
#         sns.histplot(df_filtrado['Ventas'], bins=20, kde=True, color='teal', ax=ax)
#         st.pyplot(fig)

#     with col2:
#         st.markdown("#### Ventas vs Visitas Web")
#         fig2, ax2 = plt.subplots(figsize=(6, 4))
#         sns.scatterplot(data=df_filtrado, x='Visitas_Web', y='Ventas', hue='Categoria', ax=ax2)
#         st.pyplot(fig2)

# --- CONTENIDO DE LA PESTAÑA 3: MARKETING DEL CURSO ---
with tab_curso:
    col_texto, col_imagen = st.columns([2, 1])
    
    with col_texto:
        st.subheader("¿Listo para llevar tu carrera al siguiente nivel?")
        st.write("""
        Lo que construimos hoy es solo el inicio. Para crear soluciones empresariales reales, necesitas dominar todo el ecosistema.
        
        **En el programa completo aprenderás a:**
        * 🐍 Escribir código limpio y profesional en **Python** (desde lo básico hasta avanzado).
        * 🐼 Manipular y limpiar bases de datos masivas usando **Pandas y NumPy**.
        * 📊 Crear visualizaciones de alto impacto para toma de decisiones.
        * 💻 Integrar todo tu flujo de trabajo usando **Git y GitHub directamente desde Visual Studio Code** para colaborar como un profesional.
        * 🤖 Entrenar modelos de Machine Learning y conectarlos a interfaces como esta.
        """)
        
        st.markdown("<br>", unsafe_allow_html=True)
        st.success("🔥 ¡Inscripciones abiertas con descuento especial para la comunidad de YouTube!")
        st.markdown("[👉 Haz clic aquí para ver el temario completo y asegurar tu cupo](https://tu-sitio-web.com/curso)")

    with col_imagen:
        st.image("https://images.unsplash.com/photo-1517694712202-14dd9538aa97?auto=format&fit=crop&w=500&q=60", use_container_width=True)

    # -------------------------------------------------------------------
    # SECCIÓN DE DESCARGA DEL PDF (Regalo de la Masterclass)
    # -------------------------------------------------------------------
    st.divider()
    st.subheader("🎁 Tu Regalo: Cheat Sheet de Streamlit")
    st.write("Descarga el resumen en PDF con todos los comandos que vimos hoy para que lo tengas siempre a la mano.")

    # Usamos un bloque try-except para que la app no se rompa si olvidas subir el PDF
    try:
        # Abrimos el archivo PDF en modo lectura binaria ("rb")
        with open("Cheat_Sheet_Streamlit.pdf", "rb") as pdf_file:
            PDFbyte = pdf_file.read()

        # Botón nativo de Streamlit para descargar archivos
        st.download_button(
            label="📄 Descargar Cheat Sheet en PDF",
            data=PDFbyte,
            file_name="Cheat_Sheet_Streamlit.pdf",
            mime="application/octet-stream", # Le dice al navegador que es un archivo descargable
            type="primary" # Pone el botón en color rojo/destacado
        )
    except FileNotFoundError:
        st.warning("⚠️ El archivo PDF aún no ha sido subido al repositorio. Asegúrate de llamarlo 'Cheat_Sheet_Streamlit.pdf'.")