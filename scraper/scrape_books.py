
import requests # Librería para hacer peticiones HTTP
from bs4 import BeautifulSoup # convierte HTML en algo que Python entiende
import csv # Generación de archivos
import json # Generación de archivos
import time # Manejo de tiempos de espera
import logging # Para registrar eventos y errores
from pathlib import Path # Manejo de rutas

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html" # {} es un placeholder que en Python reemplazamos con el número de página

OUTPUT_DIR = Path("output") # Manejo de rutas con pathlib, crea un objeto Path para la carpeta de salida
OUTPUT_DIR.mkdir(exist_ok=True) # Crea la carpeta de salida si no existe, evita errores si ya está creada

LOG_DIR = Path("logs") # Carpeta para logs, también usando pathlib
LOG_DIR.mkdir(exist_ok=True) # Crea la carpeta de logs si no existe

# CONFIGURACIÓN DE LA INFORMACION DE LOS LOGS
logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# FUNCIÓN PARA CONVERTIR RATINGS DE LOS LIBROS TEXTUALES A NÚMEROS
def get_rating(tag):
    """
    Convierte el rating textual del HTML (One, Two, Three...)
    a un valor numérico (1 a 5).
    """
    ratings = {
        "One": 1,
        "Two": 2,
        "Three": 3,
        "Four": 4,
        "Five": 5
    }

    for cls in tag["class"]:
        if cls in ratings:
            return ratings[cls]

    return None


# FUNCIÓN PRINCIPAL DE SCRAPING PARA OBTENER LOS LIBROS
def scrape_books(min_books=300):

    books = [] # Lista para almacenar los libros obtenidos
    seen_urls = set() # Conjunto para evitar URLs duplicadas
    page = 1

    while len(books) < min_books: # CICLO HASTA OBTENER POR LO MENOS 300 LIBROS
        try:
            url = BASE_URL.format(page) # Construye la URL de la página actual
            logging.info(f"Scraping {url}")

            response = requests.get(url, timeout=10) # Realiza la petición HTTP con un timeout para evitar bloqueos
            response.raise_for_status() # Verifica que la respuesta sea exitosa, si no lanza una excepción

            soup = BeautifulSoup(response.text, "html.parser")
            articles = soup.select("article.product_pod")

            if not articles: break # Si no hay más libros, termina el ciclo

            for book in articles:
                product_url = (
                    "https://books.toscrape.com/catalogue/" +
                    book.h3.a["href"]
                )

                if product_url in seen_urls: continue 
                seen_urls.add(product_url) # Evita que agregemos el mismo libro dos veces.

                # Limpieza precio para convertirlo a float, eliminando símbolos y caracteres no numéricos
                price_text = book.select_one(".price_color").text
                price = float(
                    price_text
                    .replace("£", "")
                    .replace("Â", "")
                    .strip()
                )

                books.append({ 
                    "title": book.h3.a["title"],
                    "price": price,
                    "availability": book.select_one(".availability").text.strip(),
                    "rating": get_rating(book.p),
                    "product_url": product_url
                }) # Agrega el libro a la lista con su información relevante

            page += 1
            time.sleep(1)

        except Exception as e: 
            logging.error(f"Error page {page}: {e}")
            time.sleep(3) 

    return books

# EJECUCIÓN PRINCIPAL DEL SCRIPT
if __name__ == "__main__": # Ejecuta la función de scraping y guarda los resultados en archivos JSON y CSV

    books = scrape_books()

    # Procedimiento para GUARDAR LOS RESULTADOS EN ARCHIVOS JSON Y CSV
    with open("output/books.json", "w", encoding="utf-8") as f:
        json.dump(books, f, indent=2, ensure_ascii=False)

    # Guardar CSV
    with open("output/books.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=books[0].keys())
        writer.writeheader()
        writer.writerows(books)

    logging.info(f"Total books scraped: {len(books)}") # Registra el número total de libros obtenidos al finalizar el proceso