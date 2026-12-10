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

opcion = ""

while opcion != "5":
    print("\n--- Inventario de equipos ---")
    print("1. Listar equipos")
    print("2. Buscar por código")
    print("3. Añadir equipo")
    print("4. Dar de baja")
    print("5. Salir")
    opcion = input("Elige una opción: ").strip()

    if opcion == "1":
        try:
            with open(RUTA_CSV, encoding="utf-8", newline="") as archivo:
                lector = csv.DictReader(archivo)

                if lector.fieldnames != CAMPOS:
                    print("La línea 1 (cabecera) no contiene las columnas esperadas.")
                else:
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
            print(f"No se encontró el archivo: {RUTA_CSV}")
        except csv.Error as error:
            print(f"No se pudo leer el CSV: {error}")

    elif opcion == "2":
        codigo_buscado = input("Código del equipo: ").strip().upper()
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

    elif opcion == "3":
        codigo = input("Código del equipo: ").strip()
        dispositivo = input("Dispositivo: ").strip()
        marca = input("Marca: ").strip()
        modelo = input("Modelo: ").strip()
        ram_texto = input("RAM en GB: ").strip()
        precio_texto = input("Precio: ").strip()
        departamento = input("Departamento: ").strip()
        estado = input("Estado: ").strip()
        equipo_nuevo = {}
        datos_validos = True

        try:
            if (
                not codigo
                or not dispositivo
                or not marca
                or not modelo
                or not ram_texto
                or not precio_texto
                or not departamento
                or not estado
            ):
                raise ValueError("todos los campos son obligatorios")

            ram = int(ram_texto)
            precio = float(precio_texto)
            equipo_nuevo = {
                "codigo": codigo,
                "dispositivo": dispositivo,
                "marca": marca,
                "modelo": modelo,
                "ram": str(ram),
                "precio": str(precio),
                "departamento": departamento,
                "estado": estado,
            }

            if RUTA_CSV.exists():
                with open(RUTA_CSV, encoding="utf-8", newline="") as archivo:
                    lector = csv.DictReader(archivo)

                    if lector.fieldnames != CAMPOS:
                        print("La cabecera de la línea 1 no es válida; no se añadió.")
                        datos_validos = False
                    else:
                        for numero_linea, equipo in enumerate(lector, start=2):
                            try:
                                codigo_existente = equipo["codigo"]
                                if not isinstance(codigo_existente, str):
                                    raise TypeError("falta el código")
                                if codigo_existente.strip().upper() == codigo.upper():
                                    print(
                                        f"El código {codigo} ya existe en la "
                                        f"fila {numero_linea}."
                                    )
                                    datos_validos = False
                            except (KeyError, TypeError, ValueError) as error:
                                print(
                                    f"Fila {numero_linea} no válida ({error}); "
                                    "no se añadió el equipo."
                                )
                                datos_validos = False
        except ValueError as error:
            print(f"No se pudo añadir el equipo: {error}.")
            datos_validos = False
        except FileNotFoundError:
            print(f"No se pudo leer el archivo: {RUTA_CSV}")
            datos_validos = False
        except csv.Error as error:
            print(f"No se pudo leer el CSV: {error}")
            datos_validos = False

        if datos_validos and equipo_nuevo:
            try:
                es_nuevo = not RUTA_CSV.exists()

                if not es_nuevo:
                    with open(RUTA_CSV, encoding="utf-8", newline="") as archivo:
                        contenido = archivo.read()
                    if contenido and not contenido.endswith("\n"):
                        with open(
                            RUTA_CSV, "a", encoding="utf-8", newline=""
                        ) as archivo:
                            archivo.write("\n")

                with open(RUTA_CSV, "a", encoding="utf-8", newline="") as archivo:
                    escritor = csv.DictWriter(archivo, fieldnames=CAMPOS)
                    if es_nuevo:
                        escritor.writeheader()
                    escritor.writerow(equipo_nuevo)

                print(f"Equipo {codigo} añadido correctamente.")
            except FileNotFoundError as error:
                print(f"No se encontró la carpeta o el archivo: {error}")
            except (OSError, csv.Error) as error:
                print(f"No se pudo guardar el equipo: {error}")

    elif opcion == "4":
        codigo_buscado = input("Código del equipo que quieres dar de baja: ").strip().upper()
        equipos = []
        equipo_encontrado = False
        datos_validos = True

        try:
            with open(RUTA_CSV, encoding="utf-8", newline="") as archivo:
                lector = csv.DictReader(archivo)

                if lector.fieldnames != CAMPOS:
                    print("La cabecera de la línea 1 no es válida; no se modificó.")
                    datos_validos = False
                else:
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
            print(f"No se encontró el archivo: {RUTA_CSV}")
            datos_validos = False
        except csv.Error as error:
            print(f"No se pudo leer el CSV: {error}")
            datos_validos = False

        if datos_validos and equipo_encontrado:
            try:
                # Para cambiar el estado, escribimos de nuevo todas las filas.
                with open(RUTA_CSV, "w", encoding="utf-8", newline="") as archivo:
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

    elif opcion == "5":
        print("Hasta luego.")
    else:
        print("Opción no válida. Elige un número del 1 al 5.")
