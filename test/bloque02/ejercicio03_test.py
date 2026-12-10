import subprocess
import sys
import tempfile
from pathlib import Path


RAIZ_PROYECTO = Path(__file__).resolve().parent.parent.parent
RUTA_SCRIPT = (
    RAIZ_PROYECTO
    / "ejercicios"
    / "bloque02"
    / "ejercicio03_conteo_departamentos.py"
)

with tempfile.TemporaryDirectory() as carpeta_temporal:
    BASE_DIR = Path(carpeta_temporal)
    ruta_datos = BASE_DIR / "datos"
    ruta_datos.mkdir()
    (ruta_datos / "usuarios.txt").write_text(
        "Ana;Sistemas\nLuis;Ventas\nEva;Sistemas\n",
        encoding="utf-8",
    )

    resultado = subprocess.run(
        [sys.executable, str(RUTA_SCRIPT)],
        cwd=BASE_DIR,
        capture_output=True,
        text=True,
        check=True,
    )

    assert "Sistemas: 2 usuarios" in resultado.stdout
    assert "Ventas: 1 usuarios" in resultado.stdout
