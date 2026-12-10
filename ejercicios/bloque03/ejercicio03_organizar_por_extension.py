import shutil
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent.parent
CARPETAS_POR_EXTENSION = {
    ".csv": "csv",
    ".json": "json",
    ".txt": "txt",
}

origen = BASE_DIR / "datos"
if not origen.is_dir():
    raise FileNotFoundError(f"No se encontró la carpeta de origen: {origen}")

ruta_resultados = BASE_DIR / "resultados"
for nombre_carpeta in CARPETAS_POR_EXTENSION.values():
    (ruta_resultados / nombre_carpeta).mkdir(parents=True, exist_ok=True)

total_copiados = 0
for archivo in sorted(origen.iterdir()):
    if not archivo.is_file():
        continue

    nombre_carpeta = CARPETAS_POR_EXTENSION.get(archivo.suffix.lower())
    if nombre_carpeta is None:
        continue

    ruta_destino = ruta_resultados / nombre_carpeta / archivo.name
    if ruta_destino.exists():
        print(f"Aviso: {ruta_destino.name} ya existe y se sobrescribirá.")

    shutil.copy(archivo, ruta_destino)
    print(f"Copiado: {archivo.name} -> resultados/{nombre_carpeta}/")
    total_copiados += 1

print(f"Total de archivos copiados: {total_copiados}")
