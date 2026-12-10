from pathlib import Path


total_usuarios = 0

ruta_usuarios = Path("datos") / "usuarios.txt"
with open(ruta_usuarios, encoding="utf-8") as archivo:
    for linea in archivo:
        linea = linea.strip()
        if not linea:
            continue

        nombre, departamento = linea.split(";")
        total_usuarios += 1
        print(f"{total_usuarios}. {nombre} - {departamento}")

print(f"Total de usuarios: {total_usuarios}")
