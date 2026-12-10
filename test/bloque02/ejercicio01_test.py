import subprocess
import sys
import tempfile
from pathlib import Path


RAIZ_PROYECTO = Path(__file__).resolve().parent.parent.parent
RUTA_SCRIPT = (
    RAIZ_PROYECTO
    / "ejercicios"
    / "bloque02"
    / "ejercicio01_registro_usuarios.py"
)

with tempfile.TemporaryDirectory() as carpeta_temporal:
    BASE_DIR = Path(carpeta_temporal)
    ruta_datos = BASE_DIR / "datos"
    ruta_datos.mkdir()
    ruta_usuarios = ruta_datos / "usuarios.txt"
    ruta_usuarios.write_text("UsuarioExistente;Sistemas\n", encoding="utf-8")

    resultado = subprocess.run(
        [sys.executable, str(RUTA_SCRIPT)],
        input="UsuarioPrueba\nAdministración\n",
        cwd=BASE_DIR,
        capture_output=True,
        text=True,
        check=True,
    )

    assert ruta_usuarios.read_text(encoding="utf-8") == (
        "UsuarioExistente;Sistemas\nUsuarioPrueba;Administración\n"
    )
    assert "registrado correctamente" in resultado.stdout
