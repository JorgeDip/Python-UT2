import importlib.util
import json
import tempfile
from pathlib import Path
from unittest.mock import patch


RAIZ_PROYECTO = Path(__file__).resolve().parent.parent.parent
RUTA_SCRIPT = (
    RAIZ_PROYECTO / "ejercicios" / "bloque05" / "ejercicio04_api_usuarios.py"
)
ESPECIFICACION = importlib.util.spec_from_file_location("api_usuarios", RUTA_SCRIPT)
modulo = importlib.util.module_from_spec(ESPECIFICACION)
ESPECIFICACION.loader.exec_module(modulo)


class RespuestaSimulada:
    def raise_for_status(self):
        return None

    def json(self):
        return [{"name": "Usuario de prueba", "email": "prueba@example.test"}]


with tempfile.TemporaryDirectory() as carpeta_temporal:
    ruta_respaldo = Path(carpeta_temporal) / "usuarios.json"
    datos_api = [{"name": "Usuario de prueba", "email": "prueba@example.test"}]

    with patch.object(modulo.requests, "get", return_value=RespuestaSimulada()):
        usuarios = modulo.obtener_usuarios(ruta_respaldo)

    assert usuarios == datos_api
    assert json.loads(ruta_respaldo.read_text(encoding="utf-8")) == datos_api

    ruta_respaldo.write_text(
        json.dumps([{"name": "Usuario local"}]),
        encoding="utf-8",
    )
    with patch.object(
        modulo.requests,
        "get",
        side_effect=modulo.requests.ConnectionError("error simulado"),
    ):
        usuarios_locales = modulo.obtener_usuarios(ruta_respaldo)

    assert usuarios_locales == [{"name": "Usuario local"}]
