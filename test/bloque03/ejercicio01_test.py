import subprocess
import sys
import tempfile
from pathlib import Path


RAIZ_PROYECTO = Path(__file__).resolve().parent.parent.parent
RUTA_SCRIPT = (
    RAIZ_PROYECTO / "ejercicios" / "bloque03" / "ejercicio01_explorador.py"
)

with tempfile.TemporaryDirectory() as carpeta_temporal:
    BASE_DIR = Path(carpeta_temporal)
    ruta_datos = BASE_DIR / "datos"
    ruta_datos.mkdir()
    (ruta_datos / "pequeno.csv").write_text("x", encoding="utf-8")
    (ruta_datos / "grande.txt").write_text("contenido de prueba", encoding="utf-8")
    (ruta_datos / "subcarpeta").mkdir()

    resultado = subprocess.run(
        [sys.executable, str(RUTA_SCRIPT)],
        cwd=BASE_DIR,
        capture_output=True,
        text=True,
        check=True,
    )

    assert "Nombre: pequeno, extensión: .csv" in resultado.stdout
    assert "Total de archivos: 2" in resultado.stdout
    assert "Archivo más grande: grande.txt" in resultado.stdout
