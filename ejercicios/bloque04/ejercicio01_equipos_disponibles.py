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


def mostrar_equipo(equipo: dict[str, str]) -> None:
    """Muestra todos los datos de un equipo."""
    print(
        f"{equipo['codigo']} - {equipo['dispositivo']} "
        f"{equipo['marca']} {equipo['modelo']} - "
        f"{equipo['ram']} GB - {equipo['precio']} € - "
        f"{equipo['departamento']} - {equipo['estado']}"
    )


def mostrar_equipos_disponibles(ruta: Path) -> None:
    """Lee el inventario y muestra los equipos disponibles."""
    try:
        with open(ruta, encoding="utf-8", newline="") as archivo:
            lector = csv.DictReader(archivo)

            if lector.fieldnames != CAMPOS:
                print("La línea 1 (cabecera) no contiene las columnas esperadas.")
                return

            for numero_linea, equipo in enumerate(lector, start=2):
                try:
                    estado = equipo["estado"]
                    if not isinstance(estado, str):
                        raise TypeError("el estado está vacío")

                    if estado.strip() == "Disponible":
                        mostrar_equipo(equipo)
                except (KeyError, TypeError, ValueError) as error:
                    print(f"Fila {numero_linea} omitida: dato no válido ({error}).")
    except FileNotFoundError:
        print(f"No se encontró el archivo: {ruta}")
    except csv.Error as error:
        print(f"No se pudo leer el CSV: {error}")


def main() -> None:
    """Ejecuta la consulta de equipos disponibles."""
    mostrar_equipos_disponibles(RUTA_CSV)


if __name__ == "__main__":
    main()
