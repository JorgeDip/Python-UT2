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

    # Revisamos los códigos actuales para no añadir uno repetido.
    if RUTA_CSV.exists():
        with open(RUTA_CSV, encoding="utf-8", newline="") as archivo:
            lector = csv.DictReader(archivo)

            if lector.fieldnames != CAMPOS:
                print("La cabecera de la línea 1 no es válida; no se añadió el equipo.")
                datos_validos = False
            else:
                for numero_linea, equipo in enumerate(lector, start=2):
                    try:
                        codigo_existente = equipo["codigo"]
                        if not isinstance(codigo_existente, str):
                            raise TypeError("falta el código")
                        if codigo_existente.strip().upper() == codigo.upper():
                            print(f"El código {codigo} ya existe en la fila {numero_linea}.")
                            datos_validos = False
                    except (KeyError, TypeError, ValueError) as error:
                        print(f"Fila {numero_linea} no válida ({error}); no se añadió el equipo.")
                        datos_validos = False
except ValueError as error:
    print(f"No se pudo añadir el equipo: {error}.")
except FileNotFoundError:
    print(f"No se pudo leer el archivo: {RUTA_CSV}")
    datos_validos = False
except csv.Error as error:
    print(f"No se pudo leer el CSV: {error}")

if datos_validos and equipo_nuevo:
    try:
        es_nuevo = not RUTA_CSV.exists()

        # Si el archivo existente no termina en salto de línea, lo añadimos.
        if not es_nuevo:
            with open(RUTA_CSV, encoding="utf-8", newline="") as archivo:
                contenido = archivo.read()
            if contenido and not contenido.endswith("\n"):
                with open(RUTA_CSV, "a", encoding="utf-8", newline="") as archivo:
                    archivo.write("\n")

        # El modo a conserva las filas y solo agrega el equipo nuevo.
        with open(RUTA_CSV, "a", encoding="utf-8", newline="") as archivo:
            escritor = csv.DictWriter(archivo, fieldnames=CAMPOS)
            if es_nuevo:
                escritor.writeheader()
            escritor.writerow(equipo_nuevo)

        print(f"Equipo {codigo} añadido correctamente.")
    except FileNotFoundError as error:
        print(f"No se encontró la carpeta o el archivo para guardar el equipo: {error}")
    except (OSError, csv.Error) as error:
        print(f"No se pudo guardar el equipo: {error}")
