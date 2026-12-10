import json
from pathlib import Path

import requests


BASE_DIR = Path(__file__).resolve().parent.parent.parent
URL_API = "https://jsonplaceholder.typicode.com/users"
RUTA_USUARIOS = BASE_DIR / "datos" / "usuarios.json"
RUTA_REMOTOS = BASE_DIR / "datos" / "usuarios_remotos.json"


def cargar_usuarios(ruta: Path) -> list[dict[str, object]] | None:
    """Lee el archivo de usuarios o inicia una lista si no existe."""
    try:
        with open(ruta, encoding="utf-8") as archivo:
            datos = json.load(archivo)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError as error:
        print(f"El archivo contiene JSON no válido: {error}")
        return None

    if not isinstance(datos, dict) or not isinstance(datos.get("usuarios"), list):
        print("El archivo debe contener una lista llamada 'usuarios'.")
        return None

    usuarios = datos["usuarios"]
    if not all(isinstance(usuario, dict) for usuario in usuarios):
        print("El archivo contiene usuarios con formato incorrecto.")
        return None
    return usuarios


def guardar_usuarios(ruta: Path, usuarios: list[dict[str, object]]) -> None:
    """Guarda los usuarios conservando las tildes y la indentación."""
    ruta.parent.mkdir(parents=True, exist_ok=True)
    with open(ruta, "w", encoding="utf-8") as archivo:
        json.dump({"usuarios": usuarios}, archivo, indent=4, ensure_ascii=False)


def pedir_texto(mensaje: str) -> str | None:
    """Solicita un texto obligatorio."""
    texto = input(mensaje).strip()
    if not texto:
        print("El valor no puede estar vacío.")
        return None
    return texto


def consultar_usuarios(usuarios: list[dict[str, object]]) -> None:
    """Muestra los datos de todos los usuarios."""
    if not usuarios:
        print("No hay usuarios registrados.")
        return

    for usuario in usuarios:
        estado = "activo" if usuario.get("activo") is True else "inactivo"
        print(
            f"{usuario.get('nombre', 'Sin nombre')} - "
            f"{usuario.get('departamento', 'Sin departamento')} - "
            f"{usuario.get('correo', 'Sin correo')} - {estado}"
        )


def anadir_usuario(usuarios: list[dict[str, object]]) -> bool:
    """Valida e incorpora un usuario si su correo no está repetido."""
    nombre = pedir_texto("Nombre: ")
    departamento = pedir_texto("Departamento: ")
    correo = pedir_texto("Correo: ")
    if nombre is None or departamento is None or correo is None:
        return False
    if "@" not in correo:
        print("El correo debe contener el carácter @.")
        return False
    if any(
        str(usuario.get("correo", "")).casefold() == correo.casefold()
        for usuario in usuarios
    ):
        print("Ya existe un usuario con ese correo.")
        return False

    usuarios.append(
        {
            "nombre": nombre,
            "departamento": departamento,
            "correo": correo,
            "activo": True,
        }
    )
    print("Usuario añadido correctamente.")
    return True


def desactivar_usuario(usuarios: list[dict[str, object]]) -> bool:
    """Desactiva el usuario que coincida con el correo indicado."""
    correo = pedir_texto("Correo del usuario que quieres desactivar: ")
    if correo is None:
        return False

    for usuario in usuarios:
        if str(usuario.get("correo", "")).casefold() == correo.casefold():
            usuario["activo"] = False
            print("Usuario desactivado correctamente.")
            return True

    print("No se encontró un usuario con ese correo.")
    return False


def importar_api(usuarios: list[dict[str, object]]) -> bool:
    """Importa usuarios de la API sin repetir los correos existentes."""
    respuesta_api = True
    try:
        respuesta = requests.get(URL_API, timeout=5)
        respuesta.raise_for_status()
    except requests.RequestException as error:
        respuesta_api = False
        print(f"No se pudo contactar con la API ({error}). Se usarán datos locales.")
        try:
            with open(RUTA_REMOTOS, encoding="utf-8") as archivo:
                datos = json.load(archivo)
        except FileNotFoundError as error:
            print(f"No se encontró el archivo de respaldo: {error.filename}")
            return False
        except json.JSONDecodeError as error:
            print(f"El archivo de respaldo contiene JSON no válido: {error}")
            return False
    else:
        try:
            datos = respuesta.json()
        except ValueError as error:
            print(f"La respuesta de la API no es JSON válido: {error}")
            return False

    if not isinstance(datos, list):
        print("Los datos importados no tienen un formato válido.")
        return False

    if respuesta_api:
        try:
            RUTA_REMOTOS.parent.mkdir(parents=True, exist_ok=True)
            with open(RUTA_REMOTOS, "w", encoding="utf-8") as archivo:
                json.dump(datos, archivo, indent=4, ensure_ascii=False)
        except OSError as error:
            print(f"No se pudo guardar la copia local de la API: {error}")

    correos = {
        str(usuario.get("correo", "")).casefold()
        for usuario in usuarios
    }
    importados = 0
    for usuario_api in datos:
        if not isinstance(usuario_api, dict):
            print("Se omitió un registro de la API con formato incorrecto.")
            continue
        try:
            nombre = usuario_api["name"]
            correo = usuario_api["email"]
            empresa = usuario_api["company"]
            if not isinstance(empresa, dict):
                raise TypeError("El campo 'company' no es un objeto.")
            departamento = empresa["name"]
        except (KeyError, TypeError) as error:
            print(f"Se omitió un registro de la API: faltan datos ({error}).")
            continue

        if not isinstance(correo, str) or not correo.strip():
            print("Se omitió un registro de la API con correo no válido.")
            continue
        if correo.casefold() in correos:
            continue

        usuarios.append(
            {
                "nombre": str(nombre),
                "departamento": str(departamento),
                "correo": correo,
                "activo": True,
            }
        )
        correos.add(correo.casefold())
        importados += 1

    print(f"Usuarios importados: {importados}")
    return importados > 0


def mostrar_menu() -> None:
    """Muestra las opciones disponibles."""
    print("\n1. Consultar usuarios")
    print("2. Añadir usuario")
    print("3. Desactivar usuario")
    print("4. Importar desde la API")
    print("0. Salir")


def main() -> None:
    """Ejecuta el menú y guarda los cambios realizados."""
    usuarios = cargar_usuarios(RUTA_USUARIOS)
    if usuarios is None:
        return

    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            consultar_usuarios(usuarios)
        elif opcion == "2":
            if anadir_usuario(usuarios):
                guardar_usuarios(RUTA_USUARIOS, usuarios)
        elif opcion == "3":
            if desactivar_usuario(usuarios):
                guardar_usuarios(RUTA_USUARIOS, usuarios)
        elif opcion == "4":
            if importar_api(usuarios):
                guardar_usuarios(RUTA_USUARIOS, usuarios)
        elif opcion == "0":
            print("Fin del programa.")
            break
        else:
            print("Opción no válida. Elige un número del 0 al 4.")


if __name__ == "__main__":
    main()
