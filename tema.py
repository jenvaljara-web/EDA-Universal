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
# Nombre de una fuente de Google Fonts
FUENTE = "Candara"
TAMANO_TEXTO_GRAFICOS = 13  # tamaño de letra dentro de los gráficos

# ---------------------------------------------------------------------------
# 3. COLORES GENERALES
# ---------------------------------------------------------------------------
# Tema oscuro
MODO_OSCURO = True

COLOR_FONDO = "#111815"             # fondo verde oscuro casi negro
COLOR_TARJETAS = "#1B2620"          # tarjetas y barra lateral
COLOR_BORDES = "#35483B"            # bordes verde grisáceo
COLOR_TEXTO = "#E8F0E9"             # texto claro
COLOR_TITULOS = "#FFFFFF"           # títulos blancos
COLOR_TEXTO_SECUNDARIO = "#A8B9AA"  # textos secundarios
COLOR_PRINCIPAL = "#16834A"         # verde navideño

# ---------------------------------------------------------------------------
# 4. ENCABEZADO (el banner grande de arriba)
# ---------------------------------------------------------------------------
# Degradado navideño: verde bosque → verde intenso → rojo carmesí
ENCABEZADO_COLOR_1 = "#0B3925"
ENCABEZADO_COLOR_2 = "#126B3D"
ENCABEZADO_COLOR_3 = "#8B1E32"
ENCABEZADO_COLOR_TEXTO = "#FFFFFF"

# ---------------------------------------------------------------------------
# 5. FORMA
# ---------------------------------------------------------------------------
REDONDEO = 16
SOMBRAS = True

# ---------------------------------------------------------------------------
# 6. COLORES DE LOS GRÁFICOS
# ---------------------------------------------------------------------------
# Ocho colores diferenciados para las categorías
PALETA = [
    "#16834A",  # Verde navideño
    "#C62845",  # Rojo carmesí
    "#D4A72C",  # Dorado
    "#3686C8",  # Azul
    "#A16BC1",  # Violeta
    "#E58A45",  # Naranja
    "#42B8B0",  # Turquesa
    "#D6DCE0"   # Gris plata
]

# Escala para valores de menor a mayor
SECUENCIAL = [
    "#D5F5DF",
    "#A5E6B8",
    "#72D394",
    "#43B875",
    "#16834A",
    "#0D6337",
    "#083D25"
]

# Escala para correlaciones: negativo → cero → positivo
DIVERGENTE = [
    "#A51D36",
    "#E58A9A",
    "#343C38",
    "#85C9A0",
    "#16834A"
]
