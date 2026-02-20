# Books Scraper RPA

## Instalar las dependencias necesarias:
pip install -r requirements.txt

## Ejecución / En la terminal, ejecutar los dos comandos por separado:
python scraper/scrape_books.py = ya hace todo el scraping y genera los archivos JSON y CSV.
streamlit run ui/app.py = Poner en marcha 

1. Ejecutar scraper para obtener los datos (CSV y JSON)
2. Iniciar la interfaz web con Streamlit
3. Filtrar o buscar libros según criterio
4. Generar reporte PDF desde la interfaz

## Archivos generados (Outputs)
- output/books.csv = datos de los libros en CSV
- output/books.json = datos de los libros en JSON
- output/report.pdf = reporte filtrado con métricas y gráfico
- report.pdf → incluye métricas (precio promedio, máximo, rating promedio), gráfico de distribución de ratings y libros destacados según búsqueda

## NOTAS DE LOS LOGS
- logs/app.log → registra errores y progreso del scraping (format="%(asctime)s - %(levelname)s - %(message)s")

## Diseño de la arquitectura
scraper/scrape_books.py = Extracción de datos desde books.toscrape.com
ui/app.py = Interfaz web para mostrar, filtrar y buscar libros
reports/report_generator.py = Genera el PDF con análisis, métricas y gráfico

## Requisitos
- Python 3.9 o superior
- Instalar dependencias: pip install -r requirements.txt

