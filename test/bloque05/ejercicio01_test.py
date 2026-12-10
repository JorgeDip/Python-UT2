import importlib.util
import json
import tempfile
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path


RAIZ_PROYECTO = Path(__file__).resolve().parent.parent.parent
RUTA_SCRIPT = (
    RAIZ_PROYECTO / "ejercicios" / "bloque05" / "ejercicio01_usuarios_activos.py"
)
ESPECIFICACION = importlib.util.spec_from_file_location("usuarios_activos", RUTA_SCRIPT)
modulo = importlib.util.module_from_spec(ESPECIFICACION)
ESPECIFICACION.loader.exec_module(modulo)

with tempfile.TemporaryDirectory() as carpeta_temporal:
    ruta_usuarios = Path(carpeta_temporal) / "datos" / "usuarios.json"
    modulo.guardar_usuarios(ruta_usuarios)
    datos = json.loads(ruta_usuarios.read_text(encoding="utf-8"))
    salida = StringIO()
    with redirect_stdout(salida):
        modulo.mostrar_usuarios_activos(ruta_usuarios)

    assert len(datos["usuarios"]) == 4
    assert "lucia@example.com" in salida.getvalue()
    assert "ines@example.com" in salida.getvalue()
    assert "alvaro@example.com" not in salida.getvalue()
    assert "oscar@example.com" not in salida.getvalue()
