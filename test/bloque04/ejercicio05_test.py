import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


RAIZ_PROYECTO = Path(__file__).resolve().parent.parent.parent

with tempfile.TemporaryDirectory() as carpeta_temporal:
    BASE_DIR = Path(carpeta_temporal)
    (BASE_DIR / "datos").mkdir()
    (BASE_DIR / "ejercicios" / "bloque04").mkdir(parents=True)
    ruta_script = (
        BASE_DIR / "ejercicios" / "bloque04" / "ejercicio05_validar_precios.py"
    )
    shutil.copy2(
        RAIZ_PROYECTO / "ejercicios" / "bloque04" / ruta_script.name,
        ruta_script,
    )
    shutil.copy2(
        RAIZ_PROYECTO / "datos" / "equipos_prueba.csv",
        BASE_DIR / "datos" / "equipos_prueba.csv",
    )

    resultado = subprocess.run(
        [sys.executable, str(ruta_script)],
        cwd=BASE_DIR,
        capture_output=True,
        text=True,
        check=True,
    )

    assert "PR01" in resultado.stdout, resultado.stdout + resultado.stderr
    assert "Fila 3" in resultado.stdout, resultado.stdout + resultado.stderr
    assert "Fila 4" in resultado.stdout, resultado.stdout + resultado.stderr
