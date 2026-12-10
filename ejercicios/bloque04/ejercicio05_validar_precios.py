import csv
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent.parent
RUTA_CSV = BASE_DIR / "datos" / "equipos_prueba.csv"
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

# El CSV de prueba contiene un precio vacío y otro que no es numérico.
try:
    with open(RUTA_CSV, encoding="utf-8", newline="") as archivo:
        lector = csv.DictReader(archivo)

        if lector.fieldnames != CAMPOS:
            print("La línea 1 (cabecera) no contiene las columnas esperadas.")
        else:
            for numero_linea, equipo in enumerate(lector, start=2):
                try:
                    precio = float(equipo["precio"])
                    print(f"{equipo['codigo']}: precio válido de {precio:.2f} €")
                except (KeyError, TypeError, ValueError) as error:
                    print(f"Fila {numero_linea} omitida: precio no válido ({error}).")
except FileNotFoundError:
    print(f"No se encontró el archivo de prueba: {RUTA_CSV}")
except csv.Error as error:
    print(f"No se pudo leer el CSV: {error}")
