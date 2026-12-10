from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent.parent

extension = input("Introduce una extensión (.csv o .json): ").strip().lower()
if not extension.startswith("."):
    extension = f".{extension}"

if extension not in {".csv", ".json"}:
    print("Extensión no válida. Usa .csv o .json.")
else:
    ruta_datos = BASE_DIR / "datos"
    archivos = sorted(
        archivo
        for archivo in ruta_datos.glob(f"*{extension}")
        if archivo.is_file()
    )

    if archivos:
        for archivo in archivos:
            print(archivo.name)
    else:
        print(f"No hay archivos con la extensión {extension} en datos/.")
