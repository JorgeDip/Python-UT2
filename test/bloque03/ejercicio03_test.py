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
    / "ejercicio03_organizar_por_extension.py"
)

with tempfile.TemporaryDirectory() as carpeta_temporal:
    BASE_DIR = Path(carpeta_temporal)
    (BASE_DIR / "ejercicios" / "bloque03").mkdir(parents=True)
    ruta_datos = BASE_DIR / "datos"
    ruta_datos.mkdir()
    (ruta_datos / "datos.csv").write_text("nuevo", encoding="utf-8")
    (ruta_datos / "usuarios.json").write_text("{}", encoding="utf-8")
    (ruta_datos / "notas.txt").write_text("texto", encoding="utf-8")
    (ruta_datos / "ignorado.xml").write_text("<raiz />", encoding="utf-8")
    ruta_csv_destino = BASE_DIR / "resultados" / "csv" / "datos.csv"
    ruta_csv_destino.parent.mkdir(parents=True)
    ruta_csv_destino.write_text("antiguo", encoding="utf-8")
    ruta_script = BASE_DIR / "ejercicios" / "bloque03" / RUTA_ORIGEN.name
    shutil.copy2(RUTA_ORIGEN, ruta_script)

    resultado = subprocess.run(
        [sys.executable, str(ruta_script)],
        cwd=BASE_DIR,
        capture_output=True,
        text=True,
        check=True,
    )

    assert ruta_csv_destino.read_text(encoding="utf-8") == "nuevo"
    assert (BASE_DIR / "resultados" / "json" / "usuarios.json").is_file()
    assert (BASE_DIR / "resultados" / "txt" / "notas.txt").is_file()
    assert not (BASE_DIR / "resultados" / "xml" / "ignorado.xml").exists()
    assert "Total de archivos copiados: 3" in resultado.stdout
    assert "ya existe y se sobrescribirá" in resultado.stdout
