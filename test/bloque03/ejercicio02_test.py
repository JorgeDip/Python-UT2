import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


RAIZ_PROYECTO = Path(__file__).resolve().parent.parent.parent
RUTA_ORIGEN = (
    RAIZ_PROYECTO
    / "ejercicios"
    / "bloque03"
    / "ejercicio02_buscar_por_extension.py"
)

with tempfile.TemporaryDirectory() as carpeta_temporal:
    BASE_DIR = Path(carpeta_temporal)
    (BASE_DIR / "ejercicios" / "bloque03").mkdir(parents=True)
    ruta_datos = BASE_DIR / "datos"
    ruta_datos.mkdir()
    (ruta_datos / "muestra.csv").write_text("dato", encoding="utf-8")
    (ruta_datos / "muestra.json").write_text("{}", encoding="utf-8")
    ruta_script = BASE_DIR / "ejercicios" / "bloque03" / RUTA_ORIGEN.name
    shutil.copy2(RUTA_ORIGEN, ruta_script)

    resultado = subprocess.run(
        [sys.executable, str(ruta_script)],
        input="CSV\n",
        cwd=BASE_DIR,
        capture_output=True,
        text=True,
        check=True,
    )

    assert "muestra.csv" in resultado.stdout
    assert "muestra.json" not in resultado.stdout
