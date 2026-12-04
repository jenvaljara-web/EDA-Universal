"""
🎨 TEMA VISUAL DEL DASHBOARD
============================
Este es el ÚNICO archivo que necesitas editar para cambiar cómo se ve la app.

Reglas:
  1. Cambia solo lo que está a la DERECHA del signo "=".
  2. Los colores van entre comillas y en formato hexadecimal: "#1d4ed8".
     Busca colores en: https://htmlcolorcodes.com/es/
  3. No borres ningún nombre de la izquierda (la app los necesita).
  4. Guarda el archivo (Ctrl + S) y recarga la página del dashboard.

Si algo se daña, vuelve a copiar este archivo desde GitHub.
"""

# ---------------------------------------------------------------------------
# 1. TEXTOS DE LA APP
# ---------------------------------------------------------------------------
TITULO = "Análisis de Bases de datos"
ICONO = "📊"  # emoji que aparece en el título y en la pestaña del navegador
SUBTITULO = (
    "Carga un archivo, diagnostica su calidad, límpialo paso a paso viendo el código "
    "pandas de cada acción y explóralo con filtros, tablas dinámicas y gráficos interactivos."
)
PIE_DE_PAGINA = "Análisis de Bases de datos · Streamlit + pandas + Plotly"

# ---------------------------------------------------------------------------
# 2. TIPOGRAFÍA
# ---------------------------------------------------------------------------
# Nombre de una fuente de Google Fonts (https://fonts.google.com), por ejemplo:
# "Inter", "Poppins", "Roboto", "Montserrat", "Nunito", "Lato"
FUENTE = "Montserrat"
TAMANO_TEXTO_GRAFICOS = 13  # tamaño de letra dentro de los gráficos

# ---------------------------------------------------------------------------
# 3. COLORES GENERALES
# ---------------------------------------------------------------------------
# ¿Tema oscuro? Pon True y cambia también los colores de abajo a tonos oscuros
# (fondo y tarjetas oscuros, texto y títulos claros).
MODO_OSCURO = True

COLOR_FONDO = "#0D1512"           # fondo de toda la página
COLOR_TARJETAS = "#16241E"        # fondo de métricas, gráficos y barra lateral
COLOR_BORDES = "#243B32"          # líneas alrededor de las tarjetas
COLOR_TEXTO = "#EDF5F1"           # texto normal de toda la app
COLOR_TITULOS = "#FFFFFF"         # títulos de cada sección
COLOR_TEXTO_SECUNDARIO = "#9CB5AA"  # descripciones y textos pequeños
COLOR_PRINCIPAL = "#008542"       # botones, pestaña activa y detalles

# ---------------------------------------------------------------------------
# 4. ENCABEZADO (el banner grande de arriba)
# ---------------------------------------------------------------------------
# Es un degradado de 3 colores: inicio → centro → final
ENCABEZADO_COLOR_1 = "#006837"
ENCABEZADO_COLOR_2 = "#5E1924"
ENCABEZADO_COLOR_3 = "#9E1B32"
ENCABEZADO_COLOR_TEXTO = "#FFFFFF"

# ---------------------------------------------------------------------------
# 5. FORMA
# ---------------------------------------------------------------------------
REDONDEO = 18  # qué tan redondeadas son las esquinas (0 = cuadradas, 30 = muy redondas)
SOMBRAS = True  # True = tarjetas con sombra · False = diseño plano

# ---------------------------------------------------------------------------
# 6. COLORES DE LOS GRÁFICOS
# ---------------------------------------------------------------------------
# Colores para las categorías, en orden (1.ª categoría, 2.ª, 3.ª…).
# Deja al menos 8 colores y procura que se distingan bien entre sí.
PALETA = [
    "#008542",  # Verde antioquia
    "#C8102E",  # Rojo carmesí
    "#F59E0B",  # Ámbar dorado
    "#38BDF8",  # Azul cielo
    "#A855F7",  # Púrpura
    "#14B8A6",  # Verde azulado
    "#F97316",  # Naranja
    "#E2E8F0"   # Gris perla claro
]

# Escala para valores de menor a mayor (del más claro al más oscuro)
SECUENCIAL = ["#DCFCE7", "#86EFAC", "#4ADE80", "#22C55E", "#008542", "#006837", "#052E16"]

# Escala para correlaciones: negativo → cero → positivo
DIVERGENTE = ["#9E1B32", "#E11D48", "#2A363B", "#22C55E", "#008542"]
```[cite: 2]
