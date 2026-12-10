from datetime import datetime
from pathlib import Path


ruta_resultados = Path("resultados")
ruta_resultados.mkdir(parents=True, exist_ok=True)
ruta_log = ruta_resultados / "app.log"
nivel = "INFO"
mensaje = "Aplicación iniciada correctamente."

fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
with open(ruta_log, "a", encoding="utf-8") as archivo:
    archivo.write(f"[{fecha}] [{nivel}] {mensaje}\n")

print("Registro de log creado en 'resultados/app.log'.")
