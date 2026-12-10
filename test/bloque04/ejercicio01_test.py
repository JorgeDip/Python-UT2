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
        BASE_DIR / "ejercicios" / "bloque04" / "ejercicio01_equipos_disponibles.py"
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
        {
            "codigo": "TST01",
            "dispositivo": "Sobremesa",
            "marca": "MarcaDemo",
            "modelo": "ModeloDisponible",
            "ram": "16",
            "precio": "650",
            "departamento": "Pruebas",
            "estado": "Disponible",
        },
        {
            "codigo": "TST02",
            "dispositivo": "Portatil",
            "marca": "MarcaDemo",
            "modelo": "ModeloEnUso",
            "ram": "8",
            "precio": "400",
            "departamento": "Pruebas",
            "estado": "En uso",
        },
    ]
    with open(
        BASE_DIR / "datos" / "equipos.csv",
        "w",
        encoding="utf-8",
        newline="",
    ) as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=CAMPOS)
        escritor.writeheader()
        escritor.writerows(filas)

    resultado = subprocess.run(
        [sys.executable, str(ruta_script)],
        cwd=BASE_DIR,
        capture_output=True,
        text=True,
        check=True,
    )

    assert "TST01" in resultado.stdout
    assert "TST02" not in resultado.stdout
