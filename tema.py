"""\
🎨 TEMA VISUAL DEL DASHBOARD\
\============================\
Este es el ÚNICO archivo que necesitas editar para cambiar cómo se ve la app.\
\
Reglas:\
    1. Cambia solo lo que está a la DERECHA del signo "=".\
    2. Los colores van entre comillas y en formato hexadecimal: "#1d4ed8".\
    3. No borres ningún nombre de la izquierda (la app los necesita).\
    4. Guarda el archivo (Ctrl + S) y recarga la página del dashboard.\
\
Si algo se daña, vuelve a copiar este archivo desde GitHub.\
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
FUENTE = "Lato"
TAMANO_TEXTO_GRAFICOS = 13  # tamaño de letra dentro de los gráficos

# ---------------------------------------------------------------------------
# 3. COLORES GENERALES
# ---------------------------------------------------------------------------
MODO_OSCURO = True

COLOR_FONDO = "#17121F"             # fondo oscuro con matiz lila
COLOR_TARJETAS = "#251B30"          # tarjetas y barra lateral
COLOR_BORDES = "#493357"            # bordes lila oscuro
COLOR_TEXTO = "#F3EAF8"             # texto claro
COLOR_TITULOS = "#FFFFFF"           # títulos blancos
COLOR_TEXTO_SECUNDARIO = "#BBAAC9"  # textos secundarios
COLOR_PRINCIPAL = "#D946EF"         # magenta intenso

# ---------------------------------------------------------------------------
# 4. ENCABEZADO (el banner grande de arriba)
# ---------------------------------------------------------------------------
ENCABEZADO_COLOR_1 = "#542078"
ENCABEZADO_COLOR_2 = "#9227A8"
ENCABEZADO_COLOR_3 = "#E12B91"
ENCABEZADO_COLOR_TEXTO = "#FFFFFF"

# ---------------------------------------------------------------------------
# 5. FORMA
# ---------------------------------------------------------------------------
REDONDEO = 18
SOMBRAS = True

# ---------------------------------------------------------------------------
# 6. COLORES DE LOS GRÁFICOS
# ---------------------------------------------------------------------------
PALETA = [
    "#D946EF",  # Magenta
    "#9B5DE5",  # Lila intenso
    "#F72585",  # Rosa fucsia
    "#7B2CBF",  # Violeta
    "#FF9F1C",  # Naranja
    "#4CC9F0",  # Azul turquesa
    "#80ED99",  # Verde claro
    "#F4D35E"   # Amarillo dorado
]

# Escala para valores de menor a mayor
SECUENCIAL = [
    "#F5D0FE",
    "#E9A8F5",
    "#DC82EB",
    "#D05AE0",
    "#C026D3",
    "#9227A8",
    "#581C6B"
]

# Escala para correlaciones: negativo → cero → positivo
DIVERGENTE = [
    "#BE123C",
    "#F9A8D4",
    "#3B3045",
    "#C4B5FD",
    "#7C3AED"
]
