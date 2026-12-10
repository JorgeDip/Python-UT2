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


def listar_equipos(ruta: Path) -> None:
    """Muestra el código, modelo, precio y estado de cada equipo."""
    try:
        with open(ruta, encoding="utf-8", newline="") as archivo:
            lector = csv.DictReader(archivo)
            if lector.fieldnames != CAMPOS:
                print("La línea 1 (cabecera) no contiene las columnas esperadas.")
                return

            for numero_linea, equipo in enumerate(lector, start=2):
                try:
                    for campo in CAMPOS:
                        if not isinstance(equipo[campo], str):
                            raise TypeError(f"falta el dato '{campo}'")
                    print(
                        f"{equipo['codigo']} - {equipo['modelo']} - "
                        f"{equipo['precio']} € - {equipo['estado']}"
                    )
                except (KeyError, TypeError, ValueError) as error:
                    print(f"Fila {numero_linea} omitida: dato no válido ({error}).")
    except FileNotFoundError:
        print(f"No se encontró el archivo: {ruta}")
    except csv.Error as error:
        print(f"No se pudo leer el CSV: {error}")


def buscar_equipo(ruta: Path, codigo_buscado: str) -> None:
    """Busca un equipo por código y muestra todos sus datos."""
    codigo_buscado = codigo_buscado.strip().upper()
    try:
        with open(ruta, encoding="utf-8", newline="") as archivo:
            lector = csv.DictReader(archivo)
            if lector.fieldnames != CAMPOS:
                print("La línea 1 (cabecera) no contiene las columnas esperadas.")
                return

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
                        return
                except (KeyError, TypeError, ValueError) as error:
                    print(f"Fila {numero_linea} no válida ({error}).")

            print(f"No se encontró el equipo con código {codigo_buscado}.")
    except FileNotFoundError:
        print(f"No se encontró el archivo: {ruta}")
    except csv.Error as error:
        print(f"No se pudo leer el CSV: {error}")


def pedir_equipo() -> dict[str, str] | None:
    """Solicita los datos de un equipo nuevo y valida los campos numéricos."""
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


def anadir_equipo(ruta: Path) -> None:
    """Comprueba el código y añade el equipo nuevo sin perder datos."""
    equipo_nuevo = pedir_equipo()
    if equipo_nuevo is None:
        return

    try:
        if ruta.exists():
            with open(ruta, encoding="utf-8", newline="") as archivo:
                lector = csv.DictReader(archivo)
                if lector.fieldnames != CAMPOS:
                    print("La cabecera de la línea 1 no es válida; no se añadió.")
                    return

                for numero_linea, equipo in enumerate(lector, start=2):
                    try:
                        codigo_existente = equipo["codigo"]
                        if not isinstance(codigo_existente, str):
                            raise TypeError("falta el código")
                        if codigo_existente.strip().upper() == equipo_nuevo["codigo"].upper():
                            print(
                                f"El código {equipo_nuevo['codigo']} ya existe "
                                f"en la fila {numero_linea}."
                            )
                            return
                    except (KeyError, TypeError, ValueError) as error:
                        print(
                            f"Fila {numero_linea} no válida ({error}); "
                            "no se añadió el equipo."
                        )
                        return
    except FileNotFoundError:
        print(f"No se pudo leer el archivo: {ruta}")
        return
    except csv.Error as error:
        print(f"No se pudo leer el CSV: {error}")
        return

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
            escritor.writerow(equipo_nuevo)

        print(f"Equipo {equipo_nuevo['codigo']} añadido correctamente.")
    except FileNotFoundError as error:
        print(f"No se encontró la carpeta o el archivo: {error}")
    except (OSError, csv.Error) as error:
        print(f"No se pudo guardar el equipo: {error}")


def dar_de_baja(ruta: Path, codigo_buscado: str) -> None:
    """Cambia a Baja el estado del equipo indicado y guarda el inventario."""
    codigo_buscado = codigo_buscado.strip().upper()
    equipos = []
    equipo_encontrado = False
    datos_validos = True

    try:
        with open(ruta, encoding="utf-8", newline="") as archivo:
            lector = csv.DictReader(archivo)
            if lector.fieldnames != CAMPOS:
                print("La cabecera de la línea 1 no es válida; no se modificó.")
                return

            for numero_linea, equipo in enumerate(lector, start=2):
                try:
                    for campo in CAMPOS:
                        if not isinstance(equipo[campo], str):
                            raise TypeError(f"falta el dato '{campo}'")

                    if equipo["codigo"].strip().upper() == codigo_buscado:
                        equipo["estado"] = "Baja"
                        equipo_encontrado = True
                    equipos.append(equipo)
                except (KeyError, TypeError, ValueError) as error:
                    print(f"Fila {numero_linea} no válida ({error}).")
                    datos_validos = False
    except FileNotFoundError:
        print(f"No se encontró el archivo: {ruta}")
        return
    except csv.Error as error:
        print(f"No se pudo leer el CSV: {error}")
        return

    if datos_validos and equipo_encontrado:
        try:
            with open(ruta, "w", encoding="utf-8", newline="") as archivo:
                escritor = csv.DictWriter(archivo, fieldnames=CAMPOS)
                escritor.writeheader()
                escritor.writerows(equipos)
            print(f"Equipo {codigo_buscado} dado de baja.")
        except FileNotFoundError as error:
            print(f"No se encontró el archivo para guardar el cambio: {error}")
        except (OSError, csv.Error) as error:
            print(f"No se pudo guardar el cambio: {error}")
    elif datos_validos:
        print(f"No se encontró el equipo con código {codigo_buscado}.")


def mostrar_menu() -> None:
    """Muestra las opciones del inventario."""
    print("\n--- Inventario de equipos ---")
    print("1. Listar equipos")
    print("2. Buscar por código")
    print("3. Añadir equipo")
    print("4. Dar de baja")
    print("5. Salir")


def main() -> None:
    """Gestiona las opciones del menú hasta que el usuario salga."""
    opcion = ""
    while opcion != "5":
        mostrar_menu()
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            listar_equipos(RUTA_CSV)
        elif opcion == "2":
            codigo = input("Código del equipo: ")
            buscar_equipo(RUTA_CSV, codigo)
        elif opcion == "3":
            anadir_equipo(RUTA_CSV)
        elif opcion == "4":
            codigo = input("Código del equipo que quieres dar de baja: ")
            dar_de_baja(RUTA_CSV, codigo)
        elif opcion == "5":
            print("Hasta luego.")
        else:
            print("Opción no válida. Elige un número del 1 al 5.")


if __name__ == "__main__":
    main()
