import json
from pathlib import Path

import requests


BASE_DIR = Path(__file__).resolve().parent.parent.parent
URL_API = "https://jsonplaceholder.typicode.com/users"
RUTA_REMOTOS = BASE_DIR / "datos" / "usuarios_remotos.json"


def guardar_usuarios(ruta: Path, usuarios: list[dict[str, object]]) -> None:
    """Guarda la respuesta de la API como JSON."""
    ruta.parent.mkdir(parents=True, exist_ok=True)
    with open(ruta, "w", encoding="utf-8") as archivo:
        json.dump(usuarios, archivo, indent=4, ensure_ascii=False)


def cargar_respaldo(ruta: Path) -> list[dict[str, object]] | None:
    """Lee la copia local si no se puede contactar con la API."""
    try:
        with open(ruta, encoding="utf-8") as archivo:
            datos = json.load(archivo)
    except FileNotFoundError:
        print(f"No hay copia local disponible: {ruta}")
        return None
    except json.JSONDecodeError as error:
        print(f"La copia local contiene JSON no válido: {error}")
        return None

    if not isinstance(datos, list):
        print("La copia local debe contener una lista de usuarios.")
        return None
    return datos


def mostrar_usuarios(usuarios: list[dict[str, object]]) -> None:
    """Muestra el nombre, el correo y la ciudad de cada usuario."""
    for usuario in usuarios:
        try:
            nombre = usuario["name"]
            correo = usuario["email"]
            direccion = usuario["address"]
            if not isinstance(direccion, dict):
                raise TypeError("El campo 'address' no es un objeto.")
            ciudad = direccion["city"]
        except (KeyError, TypeError) as error:
            print(f"No se pudo mostrar un usuario: faltan datos ({error}).")
            continue

        print(f"{nombre} - {correo} - {ciudad}")


def obtener_usuarios(ruta: Path) -> list[dict[str, object]] | None:
    """Descarga los usuarios y usa el archivo local si falla la conexión."""
    try:
        respuesta = requests.get(URL_API, timeout=5)
        respuesta.raise_for_status()
    except requests.RequestException as error:
        print(f"No se pudo acceder a la API ({error}). Se usarán datos locales.")
        return cargar_respaldo(ruta)

    try:
        datos = respuesta.json()
    except ValueError as error:
        print(f"La respuesta de la API no contiene JSON válido: {error}")
        return None

    if not isinstance(datos, list):
        print("La respuesta de la API no tiene el formato esperado.")
        return None

    guardar_usuarios(ruta, datos)
    return datos


def main() -> None:
    """Obtiene los usuarios de la API y los muestra."""
    usuarios = obtener_usuarios(RUTA_REMOTOS)
    if usuarios is not None:
        mostrar_usuarios(usuarios)


if __name__ == "__main__":
    main()
