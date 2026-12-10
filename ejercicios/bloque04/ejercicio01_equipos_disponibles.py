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

# Leemos el inventario y mostramos los equipos disponibles.
try:
    with open(RUTA_CSV, encoding="utf-8", newline="") as archivo:
        lector = csv.DictReader(archivo)

        if lector.fieldnames != CAMPOS:
            print("La línea 1 (cabecera) no contiene las columnas esperadas.")
        else:
            for numero_linea, equipo in enumerate(lector, start=2):
                try:
                    estado = equipo["estado"]
                    if not isinstance(estado, str):
                        raise TypeError("el estado está vacío")

                    if estado.strip() == "Disponible":
                        print(
                            f"{equipo['codigo']} - {equipo['dispositivo']} "
                            f"{equipo['marca']} {equipo['modelo']} - "
                            f"{equipo['ram']} GB - {equipo['precio']} € - "
                            f"{equipo['departamento']} - {estado}"
                        )
                except (KeyError, TypeError, ValueError) as error:
                    print(f"Fila {numero_linea} omitida: dato no válido ({error}).")
except FileNotFoundError:
    print(f"No se encontró el archivo: {RUTA_CSV}")
except csv.Error as error:
    print(f"No se pudo leer el CSV: {error}")
