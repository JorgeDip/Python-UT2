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


def calcular_total_inventario(ruta: Path) -> float | None:
    """Suma los precios válidos e informa de las filas que no puede sumar."""
    total = 0.0
    archivo_leido = False

    try:
        with open(ruta, encoding="utf-8", newline="") as archivo:
            lector = csv.DictReader(archivo)

            if lector.fieldnames != CAMPOS:
                print("La línea 1 (cabecera) no contiene las columnas esperadas.")
                return None

            archivo_leido = True
            for numero_linea, equipo in enumerate(lector, start=2):
                try:
                    total += float(equipo["precio"])
                except (KeyError, TypeError, ValueError) as error:
                    print(f"Fila {numero_linea} omitida: precio no válido ({error}).")
    except FileNotFoundError:
        print(f"No se encontró el archivo: {ruta}")
        return None
    except csv.Error as error:
        print(f"No se pudo leer el CSV: {error}")

    return total if archivo_leido else None


def main() -> None:
    """Calcula y muestra el valor total del inventario."""
    total = calcular_total_inventario(RUTA_CSV)
    if total is not None:
        print(f"Valor total de las filas válidas del inventario: {total:.2f} €")


if __name__ == "__main__":
    main()
