import re
import subprocess
import sys
import tempfile
from pathlib import Path


RAIZ_PROYECTO = Path(__file__).resolve().parent.parent.parent
RUTA_SCRIPT = (
    RAIZ_PROYECTO / "ejercicios" / "bloque02" / "ejercicio04_minilogger.py"
)

with tempfile.TemporaryDirectory() as carpeta_temporal:
    BASE_DIR = Path(carpeta_temporal)
    resultado = subprocess.run(
        [sys.executable, str(RUTA_SCRIPT)],
        cwd=BASE_DIR,
        capture_output=True,
        text=True,
        check=True,
    )

    ruta_log = BASE_DIR / "resultados" / "app.log"
    lineas = ruta_log.read_text(encoding="utf-8").splitlines()

    assert len(lineas) == 1
    assert re.fullmatch(
        r"\[\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}\] "
        r"\[INFO\] Aplicación iniciada correctamente\.",
        lineas[0],
    )
    assert "app.log" in resultado.stdout
