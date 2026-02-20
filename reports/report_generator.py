# IMPORTS

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    Image
) # Componentes para construir el PDF

from reportlab.lib.styles import getSampleStyleSheet # Estilos predefinidos para el PDF
from reportlab.lib.pagesizes import A4 # Tamaño de página A4
from pathlib import Path # Para manejar rutas de archivos de forma más sencilla
import matplotlib.pyplot as plt 

# FUNCIÓN PRINCIPAL

def generate_pdf(df, search_term):
    """
    Genera un reporte PDF basado en el dataset filtrado.
    """
    # PREPARACIÓN DE RUTAS PARA GUARDAR EL PDF Y EL GRÁFICO
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)

    pdf_path = output_dir / "report.pdf"
    chart_path = output_dir / "chart.png"

    pdf = SimpleDocTemplate( 
        str(pdf_path), # Ruta del PDF a generar
        pagesize=A4 # Tamaño de página A4
    )

    styles = getSampleStyleSheet() # Obtiene estilos predefinidos para usar en el PDF
    elements = [] 

    # TÍTULO
    elements.append(Paragraph("Reporte de Libros", styles["Title"]))
    elements.append(Spacer(1, 12)) # Espacio entre elementos, 1 es el ancho y 12 es la altura del espacio

    # ANÁLISIS
    elements.append(
        Paragraph(
            f"Se analizaron {len(df)} libros luego de aplicar los filtros seleccionados.",
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 12)) # Espacio entre elementos, 1 es el ancho y 12 es la altura del espacio

    # MÉTRICAS
    avg_price = df.price.mean() # Calcula el precio promedio de los libros filtrados
    max_price = df.price.max() # Calcula el precio máximo de los libros filtrados
    avg_rating = df.rating.mean() # Calcula el rating promedio de los libros filtrados

    elements.append(Paragraph("Métricas", styles["Heading2"]))

    # Funcion precio promedio
    elements.append(
        Paragraph(f"Precio promedio: £{avg_price:.2f}", styles["Normal"])
    )
    # Funcion precio máximo
    elements.append(
        Paragraph(f"Precio máximo: £{max_price:.2f}", styles["Normal"])
    )
    # Funcion rating promedio
    elements.append(
        Paragraph(f"Rating promedio: {avg_rating:.2f}", styles["Normal"])
    )

    elements.append(Spacer(1, 16)) # Espacio entre elementos, 1 es el ancho y 12 es la altura del espacio

    # GRÁFICO

    plt.figure(figsize=(5, 4)) # Tamaño del gráfico
    df.rating.value_counts().sort_index().plot(kind="bar") # Gráfico de barras de la distribución de ratings
    plt.title("Distribución de Ratings") # Título del gráfico
    plt.tight_layout() # Ajusta el diseño para que no se corten los elementos
    plt.savefig(chart_path) # Guarda el gráfico como imagen en la ruta especificada
    plt.close() # Cierra la figura para liberar memoria

    # Inserta el gráfico en el PDF
    elements.append(Paragraph("Distribución de ratings", styles["Heading2"])) # Subtítulo

    elements.append(Spacer(1, 10)) # Espacio entre elementos, 1 es el ancho y 12 es la altura del espacio

    elements.append(Image(str(chart_path), width=300, height=220)) # Inserta la imagen del gráfico

    elements.append(Spacer(1, 20)) # Espacio entre elementos, 1 es el ancho y 12 es la altura del espacio

    # TABLA DE LIBROS
    # Si el usuario ingresó un término de búsqueda, se muestra una tabla con los libros destacados
    if search_term: 
        elements.append(Paragraph("Libros destacados", styles["Heading2"]))

        table_data = [["Título", "Precio", "Rating", "URL"]]

        for _, row in df.head(5).iterrows(): 
            table_data.append([ 
                row.title,
                f"£{row.price:.2f}",
                row.rating,
                row.product_url
            ])

        elements.append(Table(table_data)) # Agrega la tabla al PDF

    # BUILD FINAL (CRÍTICO)
    pdf.build(elements)