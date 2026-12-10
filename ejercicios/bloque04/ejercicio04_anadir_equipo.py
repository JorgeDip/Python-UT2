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


def pedir_equipo() -> dict[str, str] | None:
    """Solicita los datos y comprueba que tengan un formato válido."""
    codigo = input("Código del equipo: ").strip()
    dispositivo = input("Dispositivo: ").strip()
    marca = input("Marca: ").strip()
    modelo = input("Modelo: ").strip()
    ram_texto = input("RAM en GB: ").strip()
    precio_texto = input("Precio: ").strip()
    departamento = input("Departamento: ").strip()
    estado = input("Estado: ").strip()

    try:
        if not all(
            [
                codigo,
                dispositivo,
                marca,
                modelo,
                ram_texto,
                precio_texto,
                departamento,
                estado,
            ]
        ):
            raise ValueError("todos los campos son obligatorios")

        ram = int(ram_texto)
        precio = float(precio_texto)
    except ValueError as error:
        print(f"No se pudo añadir el equipo: {error}.")
        return None

    return {
        "codigo": codigo,
        "dispositivo": dispositivo,
        "marca": marca,
        "modelo": modelo,
        "ram": str(ram),
        "precio": str(precio),
        "departamento": departamento,
        "estado": estado,
    }


def codigo_duplicado(ruta: Path, codigo: str) -> bool | None:
    """Comprueba si el código ya existe; None indica que el CSV no es válido."""
    if not ruta.exists():
        return False

    try:
        with open(ruta, encoding="utf-8", newline="") as archivo:
            lector = csv.DictReader(archivo)
            if lector.fieldnames != CAMPOS:
                print("La cabecera de la línea 1 no es válida; no se añadió el equipo.")
                return None

            for numero_linea, equipo in enumerate(lector, start=2):
                try:
                    codigo_existente = equipo["codigo"]
                    if not isinstance(codigo_existente, str):
                        raise TypeError("falta el código")
                    if codigo_existente.strip().upper() == codigo.upper():
                        print(f"El código {codigo} ya existe en la fila {numero_linea}.")
                        return True
                except (KeyError, TypeError, ValueError) as error:
                    print(
                        f"Fila {numero_linea} no válida ({error}); "
                        "no se añadió el equipo."
                    )
                    return None
    except FileNotFoundError:
        print(f"No se pudo leer el archivo: {ruta}")
        return None
    except csv.Error as error:
        print(f"No se pudo leer el CSV: {error}")
        return None

    return False


def guardar_equipo(ruta: Path, equipo: dict[str, str]) -> None:
    """Añade un equipo al CSV sin sobrescribir las filas existentes."""
    try:
        es_nuevo = not ruta.exists()

        if not es_nuevo:
            with open(ruta, encoding="utf-8", newline="") as archivo:
                contenido = archivo.read()
            if contenido and not contenido.endswith("\n"):
                with open(ruta, "a", encoding="utf-8", newline="") as archivo:
                    archivo.write("\n")

        with open(ruta, "a", encoding="utf-8", newline="") as archivo:
            escritor = csv.DictWriter(archivo, fieldnames=CAMPOS)
            if es_nuevo:
                escritor.writeheader()
            escritor.writerow(equipo)
    except FileNotFoundError as error:
        print(f"No se encontró la carpeta o el archivo para guardar el equipo: {error}")
        return
    except (OSError, csv.Error) as error:
        print(f"No se pudo guardar el equipo: {error}")
        return

    print(f"Equipo {equipo['codigo']} añadido correctamente.")


def anadir_equipo(ruta: Path) -> None:
    """Valida los datos, evita códigos repetidos y añade el equipo."""
    equipo = pedir_equipo()
    if equipo is None:
        return

    duplicado = codigo_duplicado(ruta, equipo["codigo"])
    if duplicado is False:
        guardar_equipo(ruta, equipo)


def main() -> None:
    """Solicita y añade un equipo al inventario."""
    anadir_equipo(RUTA_CSV)


if __name__ == "__main__":
    main()
