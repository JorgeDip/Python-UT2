import subprocess
import sys
import tempfile
from pathlib import Path


RAIZ_PROYECTO = Path(__file__).resolve().parent.parent.parent
RUTA_SCRIPT = (
    RAIZ_PROYECTO
    / "ejercicios"
    / "bloque02"
    / "ejercicio02_listado_usuarios.py"
)

with tempfile.TemporaryDirectory() as carpeta_temporal:
    BASE_DIR = Path(carpeta_temporal)
    ruta_datos = BASE_DIR / "datos"
    ruta_datos.mkdir()
    (ruta_datos / "usuarios.txt").write_text(
        "Ana;Sistemas\n\nLuis;Ventas\n",
        encoding="utf-8",
    )

    resultado = subprocess.run(
        [sys.executable, str(RUTA_SCRIPT)],
        cwd=BASE_DIR,
        capture_output=True,
        text=True,
        check=True,
    )

    assert "1. Ana - Sistemas" in resultado.stdout
    assert "2. Luis - Ventas" in resultado.stdout
    assert "Total de usuarios: 2" in resultado.stdout
