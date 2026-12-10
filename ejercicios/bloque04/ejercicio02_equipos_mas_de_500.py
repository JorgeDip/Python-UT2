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


def mostrar_equipos_mas_de_500(ruta: Path) -> None:
    """Muestra los equipos cuyo precio supera los 500 euros."""
    try:
        with open(ruta, encoding="utf-8", newline="") as archivo:
            lector = csv.DictReader(archivo)

            if lector.fieldnames != CAMPOS:
                print("La línea 1 (cabecera) no contiene las columnas esperadas.")
                return

            for numero_linea, equipo in enumerate(lector, start=2):
                try:
                    precio = float(equipo["precio"])
                    if precio > 500:
                        print(
                            f"{equipo['codigo']} - {equipo['modelo']}: "
                            f"{precio:.2f} €"
                        )
                except (KeyError, TypeError, ValueError) as error:
                    print(f"Fila {numero_linea} omitida: precio no válido ({error}).")
    except FileNotFoundError:
        print(f"No se encontró el archivo: {ruta}")
    except csv.Error as error:
        print(f"No se pudo leer el CSV: {error}")


def main() -> None:
    """Ejecuta el filtrado de equipos por precio."""
    mostrar_equipos_mas_de_500(RUTA_CSV)


if __name__ == "__main__":
    main()
