import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent.parent
RUTA_USUARIOS = BASE_DIR / "datos" / "usuarios.json"


def guardar_usuarios(ruta: Path) -> None:
    """Crea el archivo de ejemplo con cuatro usuarios ficticios."""
    usuarios = {
        "usuarios": [
            {
                "nombre": "Lucía Fernández",
                "departamento": "Administración",
                "correo": "lucia@example.com",
                "activo": True,
            },
            {
                "nombre": "Álvaro Martín",
                "departamento": "Sistemas",
                "correo": "alvaro@example.com",
                "activo": False,
            },
            {
                "nombre": "Inés García",
                "departamento": "Ventas",
                "correo": "ines@example.com",
                "activo": True,
            },
            {
                "nombre": "Óscar Núñez",
                "departamento": "Dirección",
                "correo": "oscar@example.com",
                "activo": False,
            },
        ]
    }

    ruta.parent.mkdir(parents=True, exist_ok=True)
    with open(ruta, "w", encoding="utf-8") as archivo:
        json.dump(usuarios, archivo, indent=4, ensure_ascii=False)


def mostrar_usuarios_activos(ruta: Path) -> None:
    """Lee el JSON y muestra únicamente los usuarios activos."""
    try:
        with open(ruta, encoding="utf-8") as archivo:
            datos = json.load(archivo)
    except FileNotFoundError:
        print(f"No se encontró el archivo: {ruta}")
        return
    except json.JSONDecodeError as error:
        print(f"El archivo JSON no es válido: {error}")
        return

    if not isinstance(datos, dict) or not isinstance(datos.get("usuarios"), list):
        print("El JSON debe contener una lista llamada 'usuarios'.")
        return

    print("Usuarios activos:")
    for usuario in datos["usuarios"]:
        if isinstance(usuario, dict) and usuario.get("activo") is True:
            print(
                f"{usuario.get('nombre', 'Sin nombre')} - "
                f"{usuario.get('departamento', 'Sin departamento')} - "
                f"{usuario.get('correo', 'Sin correo')}"
            )


def main() -> None:
    """Crea el archivo de ejemplo y consulta los usuarios activos."""
    guardar_usuarios(RUTA_USUARIOS)
    mostrar_usuarios_activos(RUTA_USUARIOS)


if __name__ == "__main__":
    main()
