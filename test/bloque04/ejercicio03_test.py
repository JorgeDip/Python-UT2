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
        BASE_DIR / "ejercicios" / "bloque04" / "ejercicio03_total_inventario.py"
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
        ["TST01", "Sobremesa", "MarcaDemo", "ModeloUno", "8", "100.25", "Pruebas", "Disponible"],
        ["TST02", "Portatil", "MarcaDemo", "ModeloDos", "16", "200.75", "Pruebas", "En uso"],
        ["TST03", "Portatil", "MarcaDemo", "ModeloTres", "8", "", "Pruebas", "Disponible"],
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

    resultado = subprocess.run(
        [sys.executable, str(ruta_script)],
        cwd=BASE_DIR,
        capture_output=True,
        text=True,
        check=True,
    )

    assert "301.00" in resultado.stdout
    assert "Fila 4" in resultado.stdout
