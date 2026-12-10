from pathlib import Path


usuarios_por_departamento = {}

ruta_usuarios = Path("datos") / "usuarios.txt"
if not ruta_usuarios.exists():
    raise SystemExit(f"No se encontró el archivo de usuarios: {ruta_usuarios}")

with open(ruta_usuarios, encoding="utf-8") as archivo:
    for linea in archivo:
        linea = linea.strip()
        if not linea:
            continue

        _, departamento = linea.split(";")
        if departamento not in usuarios_por_departamento:
            usuarios_por_departamento[departamento] = 0
        usuarios_por_departamento[departamento] += 1

for departamento, cantidad in usuarios_por_departamento.items():
    print(f"{departamento}: {cantidad} usuarios")
