import csv
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent.parent
RUTA_CSV = BASE_DIR / "datos" / "equipos.csv"
CAMPOS = [
    "codigo",
    "dispositivo",
    "marca",
    "modelo",
    "ram",
    "precio",
    "departamento",
    "estado",
]

total = 0.0
archivo_leido = False

# Sumamos el precio de cada fila válida del inventario.
try:
    with open(RUTA_CSV, encoding="utf-8", newline="") as archivo:
        lector = csv.DictReader(archivo)

        if lector.fieldnames != CAMPOS:
            print("La línea 1 (cabecera) no contiene las columnas esperadas.")
        else:
            archivo_leido = True
            for numero_linea, equipo in enumerate(lector, start=2):
                try:
                    total += float(equipo["precio"])
                except (KeyError, TypeError, ValueError) as error:
                    print(f"Fila {numero_linea} omitida: precio no válido ({error}).")
except FileNotFoundError:
    print(f"No se encontró el archivo: {RUTA_CSV}")
except csv.Error as error:
    print(f"No se pudo leer el CSV: {error}")

if archivo_leido:
    print(f"Valor total de las filas válidas del inventario: {total:.2f} €")
