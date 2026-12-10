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

codigo_buscado = input("Código del equipo que quieres buscar: ").strip().upper()
equipo_encontrado = False

try:
    with open(RUTA_CSV, encoding="utf-8", newline="") as archivo:
        lector = csv.DictReader(archivo)

        if lector.fieldnames != CAMPOS:
            print("La línea 1 (cabecera) no contiene las columnas esperadas.")
        else:
            for numero_linea, equipo in enumerate(lector, start=2):
                try:
                    codigo = equipo["codigo"]
                    if not isinstance(codigo, str):
                        raise TypeError("falta el código")

                    if codigo.strip().upper() == codigo_buscado:
                        equipo_encontrado = True
                        for campo in CAMPOS:
                            valor = equipo[campo]
                            if not isinstance(valor, str):
                                raise TypeError(f"falta el dato '{campo}'")
                            print(f"{campo}: {valor}")
                        break
                except (KeyError, TypeError, ValueError) as error:
                    print(f"Fila {numero_linea} no válida ({error}).")

            if not equipo_encontrado:
                print(f"No se encontró el equipo con código {codigo_buscado}.")
except FileNotFoundError:
    print(f"No se encontró el archivo: {RUTA_CSV}")
except csv.Error as error:
    print(f"No se pudo leer el CSV: {error}")
