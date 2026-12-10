from pathlib import Path


nombre = input("Introduce el nombre: ")
departamento = input("Introduce el departamento: ")

ruta_usuarios = Path("datos") / "usuarios.txt"
with open(ruta_usuarios, "a", encoding="utf-8") as archivo:
    archivo.write(f"{nombre};{departamento}\n")

print(f"Usuario {nombre} registrado correctamente en el departamento {departamento}.")
