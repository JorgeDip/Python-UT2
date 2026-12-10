import subprocess
import sys
from pathlib import Path


RAIZ_PROYECTO = Path(__file__).resolve().parent.parent.parent
RUTA_SCRIPT = (
    RAIZ_PROYECTO / "ejercicios" / "bloque00" / "ejercicio01_hola.py"
)

resultado = subprocess.run(
    [sys.executable, str(RUTA_SCRIPT)],
    capture_output=True,
    text=True,
    check=True,
)

assert resultado.stdout.strip() == sys.executable
