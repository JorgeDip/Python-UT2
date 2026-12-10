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


def buscar_equipo(ruta: Path, codigo_buscado: str) -> dict[str, str] | None:
    """Busca un equipo por código y muestra sus datos si lo encuentra."""
    codigo_buscado = codigo_buscado.strip().upper()
    try:
        with open(ruta, encoding="utf-8", newline="") as archivo:
            lector = csv.DictReader(archivo)

            if lector.fieldnames != CAMPOS:
                print("La línea 1 (cabecera) no contiene las columnas esperadas.")
                return None

            for numero_linea, equipo in enumerate(lector, start=2):
                try:
                    codigo = equipo["codigo"]
                    if not isinstance(codigo, str):
                        raise TypeError("falta el código")

                    if codigo.strip().upper() == codigo_buscado:
                        for campo in CAMPOS:
                            valor = equipo[campo]
                            if not isinstance(valor, str):
                                raise TypeError(f"falta el dato '{campo}'")
                            print(f"{campo}: {valor}")
                        return equipo
                except (KeyError, TypeError, ValueError) as error:
                    print(f"Fila {numero_linea} no válida ({error}).")

            print(f"No se encontró el equipo con código {codigo_buscado}.")
    except FileNotFoundError:
        print(f"No se encontró el archivo: {ruta}")
    except csv.Error as error:
        print(f"No se pudo leer el CSV: {error}")
    return None


def main() -> None:
    """Solicita un código y busca el equipo correspondiente."""
    codigo = input("Código del equipo que quieres buscar: ")
    buscar_equipo(RUTA_CSV, codigo)


if __name__ == "__main__":
    main()
