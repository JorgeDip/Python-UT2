from contextlib import redirect_stdout
import importlib.util
import io
import json
import tempfile
from pathlib import Path
from unittest.mock import patch

import requests


RAIZ_PROYECTO = Path(__file__).resolve().parent.parent.parent
RUTA_SCRIPT = (
    RAIZ_PROYECTO / "ejercicios" / "bloque05" / "ejercicio05_menu_usuarios.py"
)
ESPECIFICACION = importlib.util.spec_from_file_location("menu_usuarios", RUTA_SCRIPT)
modulo = importlib.util.module_from_spec(ESPECIFICACION)
ESPECIFICACION.loader.exec_module(modulo)


class RespuestaSimulada:
    def raise_for_status(self):
        return None

    def json(self):
        return [
            {
                "name": "Usuario duplicado",
                "email": "NUEVO@example.test",
                "company": {"name": "Ventas"},
            },
            {
                "name": "Usuario API",
                "email": "api@example.test",
                "company": {"name": "Sistemas"},
            },
        ]


usuarios = [
    {
        "nombre": "Usuario existente",
        "departamento": "Pruebas",
        "correo": "existente@example.test",
        "activo": True,
    }
]

with patch("builtins.input", side_effect=["Usuario nuevo", "Pruebas", "nuevo@example.test"]):
    assert modulo.anadir_usuario(usuarios)
with patch("builtins.input", side_effect=["NUEVO@example.test"]):
    assert modulo.desactivar_usuario(usuarios)

with patch.object(modulo.requests, "get", return_value=RespuestaSimulada()):
    assert modulo.importar_api(usuarios)

assert len(usuarios) == 3
assert usuarios[1]["activo"] is False
assert usuarios[2]["correo"] == "api@example.test"
assert usuarios[2]["departamento"] == "Sistemas"

with tempfile.TemporaryDirectory() as carpeta_temporal:
    ruta_respaldo = Path(carpeta_temporal) / "usuarios_remotos.json"
    with (
        patch.object(modulo, "RUTA_REMOTOS", ruta_respaldo),
        patch.object(modulo.requests, "get", return_value=RespuestaSimulada()),
    ):
        assert modulo.importar_api([])
    assert json.loads(ruta_respaldo.read_text(encoding="utf-8")) == (
        RespuestaSimulada().json()
    )

with tempfile.TemporaryDirectory() as carpeta_temporal:
    ruta_usuarios = Path(carpeta_temporal) / "usuarios.json"
    modulo.guardar_usuarios(ruta_usuarios, usuarios)
    usuarios_guardados = modulo.cargar_usuarios(ruta_usuarios)
    assert usuarios_guardados == usuarios

with tempfile.TemporaryDirectory() as carpeta_temporal:
    ruta_respaldo = Path(carpeta_temporal) / "usuarios_remotos.json"
    ruta_respaldo.write_text(
        json.dumps(
            [
                {
                    "name": "Usuario duplicado",
                    "email": "API@example.test",
                    "company": {"name": "Ventas"},
                },
                {
                    "name": "Usuario local",
                    "email": "local@example.test",
                    "company": {"name": "Sistemas"},
                },
            ]
        ),
        encoding="utf-8",
    )
    usuarios_respaldo = [
        {"correo": "api@example.test"},
    ]
    salida = io.StringIO()
    with (
        patch.object(modulo, "RUTA_REMOTOS", ruta_respaldo),
        patch.object(modulo.requests, "get", side_effect=requests.ConnectionError),
        redirect_stdout(salida),
    ):
        assert modulo.importar_api(usuarios_respaldo)
    assert "no se pudo contactar con la api" in salida.getvalue().casefold()
    assert "se usarán datos locales" in salida.getvalue().casefold()
    assert len(usuarios_respaldo) == 2
    assert usuarios_respaldo[1]["correo"] == "local@example.test"

    ruta_respaldo.write_text("{", encoding="utf-8")
    salida = io.StringIO()
    with (
        patch.object(modulo, "RUTA_REMOTOS", ruta_respaldo),
        patch.object(modulo.requests, "get", side_effect=requests.ConnectionError),
        redirect_stdout(salida),
    ):
        assert not modulo.importar_api([])
    assert "archivo de respaldo contiene" in salida.getvalue().casefold()

    ruta_respaldo.unlink()
    salida = io.StringIO()
    with (
        patch.object(modulo, "RUTA_REMOTOS", ruta_respaldo),
        patch.object(modulo.requests, "get", side_effect=requests.ConnectionError),
        redirect_stdout(salida),
    ):
        assert not modulo.importar_api([])
    assert "no se encontró el archivo de respaldo" in salida.getvalue().casefold()
