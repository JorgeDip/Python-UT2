import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent.parent
RUTA_USUARIOS = BASE_DIR / "datos" / "usuarios.json"


def leer_usuarios(ruta: Path) -> list[dict[str, object]] | None:
    """Lee los usuarios; devuelve una lista vacía si aún no existe el archivo."""
    try:
        with open(ruta, encoding="utf-8") as archivo:
            datos = json.load(archivo)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError as error:
        print(f"No se puede modificar el archivo: JSON no válido ({error}).")
        return None

    if not isinstance(datos, dict) or not isinstance(datos.get("usuarios"), list):
        print("No se puede modificar el archivo: falta la lista 'usuarios'.")
        return None

    usuarios = datos["usuarios"]
    if not all(isinstance(usuario, dict) for usuario in usuarios):
        print("No se puede modificar el archivo: hay usuarios con formato incorrecto.")
        return None

    return usuarios


def guardar_usuarios(ruta: Path, usuarios: list[dict[str, object]]) -> None:
    """Guarda la lista de usuarios en formato JSON legible."""
    ruta.parent.mkdir(parents=True, exist_ok=True)
    with open(ruta, "w", encoding="utf-8") as archivo:
        json.dump({"usuarios": usuarios}, archivo, indent=4, ensure_ascii=False)


def pedir_usuario() -> dict[str, object] | None:
    """Solicita y valida los datos del usuario nuevo."""
    nombre = input("Nombre: ").strip()
    departamento = input("Departamento: ").strip()
    correo = input("Correo: ").strip()

    if not nombre or not departamento or not correo:
        print("El nombre, el departamento y el correo son obligatorios.")
        return None
    if "@" not in correo:
        print("El correo debe contener el carácter @.")
        return None

    return {
        "nombre": nombre,
        "departamento": departamento,
        "correo": correo,
        "activo": True,
    }


def main() -> None:
    """Añade un usuario sin perder los registros existentes."""
    usuarios = leer_usuarios(RUTA_USUARIOS)
    if usuarios is None:
        return

    usuario = pedir_usuario()
    if usuario is None:
        return

    usuarios.append(usuario)
    guardar_usuarios(RUTA_USUARIOS, usuarios)
    print(f"Usuario {usuario['nombre']} añadido correctamente.")


if __name__ == "__main__":
    main()
