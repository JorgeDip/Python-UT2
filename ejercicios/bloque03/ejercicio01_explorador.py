from pathlib import Path


ruta_datos = Path("datos")
ruta_datos.mkdir(parents=True, exist_ok=True)

archivos = sorted(ruta_datos.iterdir())
archivos = [archivo for archivo in archivos if archivo.is_file()]

for archivo in archivos:
    extension = archivo.suffix or "sin extensión"
    tamano_kb = archivo.stat().st_size / 1024
    print(
        f"Nombre: {archivo.stem}, extensión: {extension}, "
        f"tamaño: {tamano_kb:.2f} KB"
    )

print(f"Total de archivos: {len(archivos)}")

if archivos:
    archivo_mayor = max(archivos, key=lambda archivo: archivo.stat().st_size)
    tamano_mayor_kb = archivo_mayor.stat().st_size / 1024
    print(
        f"Archivo más grande: {archivo_mayor.name} "
        f"({tamano_mayor_kb:.2f} KB)"
    )
else:
    print("Archivo más grande: no hay archivos")
