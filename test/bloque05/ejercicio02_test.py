import importlib.util
import json
import tempfile
from pathlib import Path
from unittest.mock import patch


RAIZ_PROYECTO = Path(__file__).resolve().parent.parent.parent
RUTA_SCRIPT = (
    RAIZ_PROYECTO / "ejercicios" / "bloque05" / "ejercicio02_anadir_usuario.py"
)
ESPECIFICACION = importlib.util.spec_from_file_location("anadir_usuario", RUTA_SCRIPT)
modulo = importlib.util.module_from_spec(ESPECIFICACION)
ESPECIFICACION.loader.exec_module(modulo)

with tempfile.TemporaryDirectory() as carpeta_temporal:
    ruta_usuarios = Path(carpeta_temporal) / "datos" / "usuarios.json"
    ruta_usuarios.parent.mkdir()
    ruta_usuarios.write_text(
        json.dumps(
            {
                "usuarios": [
                    {
                        "nombre": "Usuario existente",
                        "departamento": "Sistemas",
                        "correo": "existente@example.test",
                        "activo": True,
                    }
                ]
            }
        ),
        encoding="utf-8",
    )
    modulo.RUTA_USUARIOS = ruta_usuarios

    with patch("builtins.input", side_effect=["Usuario nuevo", "Pruebas", "nuevo@example.test"]):
        modulo.main()

    usuarios = json.loads(ruta_usuarios.read_text(encoding="utf-8"))["usuarios"]
    assert len(usuarios) == 2
    assert usuarios[0]["correo"] == "existente@example.test"
    assert usuarios[1] == {
        "nombre": "Usuario nuevo",
        "departamento": "Pruebas",
        "correo": "nuevo@example.test",
        "activo": True,
    }
