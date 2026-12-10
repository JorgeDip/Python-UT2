import sys


def mostrar_interprete() -> None:
    """Muestra la ruta del intérprete de Python utilizado."""
    print(sys.executable)


if __name__ == "__main__":
    mostrar_interprete()
