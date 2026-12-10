import csv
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
        BASE_DIR / "ejercicios" / "bloque04" / "ejercicio06_buscar_equipo.py"
    )
    shutil.copy2(
        RAIZ_PROYECTO / "ejercicios" / "bloque04" / ruta_script.name,
        ruta_script,
    )

    CAMPOS = [
        "codigo",
        "dispositivo",
        "marca",
        "modelo",
        "ram",
        "precio",
        "departamento",
        "estado",
    ]
    filas = [
        ["TST01", "Sobremesa", "MarcaDemo", "ModeloUno", "8", "400", "Pruebas", "Disponible"],
        ["TST02", "Portatil", "MarcaDemo", "ModeloDos", "16", "700", "Pruebas", "En uso"],
    ]
    with open(
        BASE_DIR / "datos" / "equipos.csv",
        "w",
        encoding="utf-8",
        newline="",
    ) as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(CAMPOS)
        escritor.writerows(filas)

    resultado_encontrado = subprocess.run(
        [sys.executable, str(ruta_script)],
        input="TST02\n",
        cwd=BASE_DIR,
        capture_output=True,
        text=True,
        check=True,
    )
    resultado_ausente = subprocess.run(
        [sys.executable, str(ruta_script)],
        input="NOEXISTE\n",
        cwd=BASE_DIR,
        capture_output=True,
        text=True,
        check=True,
    )

    assert "codigo: TST02" in resultado_encontrado.stdout
    assert "modelo: ModeloDos" in resultado_encontrado.stdout
    assert "No se encontró el equipo" in resultado_ausente.stdout
