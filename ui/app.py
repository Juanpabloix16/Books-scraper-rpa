# IMPORTS
import sys # Para manipular rutas y agregar la raíz del proyecto al PYTHONPATH
from pathlib import Path

# Agrega la raíz del proyecto al PYTHONPATH
ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT_DIR))

import streamlit as st # Streamlit: framework para crear interfaces web simples en Python
import pandas as pd # Pandas: manejo de datos tabulares (DataFrame)

from reports.report_generator import generate_pdf # Función que genera el PDF del reporte

# CARGA DE DATOS

# Carga los datos desde el archivo JSON generado por el script de scraping
df = pd.read_json("output/books.json")

# CONFIGURACIÓN DE LA INTERFAZ 
st.title("Books Scraper Dashboard") # Título principal

# FILTRO POR PRECIO
# Slider para seleccionar el rango de precios, con límites basados en los datos cargados
min_price, max_price = st.slider(
    "Rango de precio",
    float(df.price.min()),   # precio mínimo disponible
    float(df.price.max()),   # precio máximo disponible
    (10.0, 50.0)             # rango inicial por defecto
)

# FILTRO POR RATING
# Selector múltiple para elegir ratings (1 a 5 estrellas)
rating = st.multiselect(
    "Rating (estrellas)",
    sorted(df.rating.unique()),          # valores posibles
    default=sorted(df.rating.unique())   # selecciona todos por defecto
)

# BÚSQUEDA POR TÍTULO
# Campo de texto para buscar libros por nombre
search = st.text_input("Buscar por título")

# APLICACIÓN DE FILTROS

# Filtrado del DataFrame según precio y rating
filtered = df[
    (df.price >= min_price) &
    (df.price <= max_price) &
    (df.rating.isin(rating))
]

# Si el usuario escribió algo en la búsqueda,
# se filtra por coincidencia parcial en el título
if search:
    filtered = filtered[
        filtered.title.str.contains(search, case=False)
    ]

# VISUALIZACIÓN DE DATOS
st.dataframe(filtered) # Muestra la tabla con los libros filtrados

# GENERACIÓN DEL REPORTE PDF
if st.button("Generar Reporte PDF"): # Botón para generar el reporte

    # Genera el PDF usando solo los datos filtrados
    generate_pdf(filtered, search)

    # Mensaje de confirmación al usuario
    st.success("Reporte generado en output/report.pdf")