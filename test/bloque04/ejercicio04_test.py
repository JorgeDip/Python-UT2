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
        BASE_DIR / "ejercicios" / "bloque04" / "ejercicio04_anadir_equipo.py"
    )
    shutil.copy2(
        RAIZ_PROYECTO / "ejercicios" / "bloque04" / ruta_script.name,
        ruta_script,
    )

    contenido = (
        "codigo,dispositivo,marca,modelo,ram,precio,departamento,estado\n"
        "TST01,Sobremesa,MarcaDemo,ModeloUno,8,400,Pruebas,Disponible"
    )
    with open(
        BASE_DIR / "datos" / "equipos.csv",
        "w",
        encoding="utf-8",
        newline="",
    ) as archivo:
        archivo.write(contenido)

    datos_equipo = [
        "TST02",
        "Portatil",
        "MarcaDemo",
        "ModeloDos",
        "16",
        "750.5",
        "Pruebas",
        "Disponible",
    ]
    resultado = subprocess.run(
        [sys.executable, str(ruta_script)],
        input="\n".join(datos_equipo) + "\n",
        cwd=BASE_DIR,
        capture_output=True,
        text=True,
        check=True,
    )

    with open(
        BASE_DIR / "datos" / "equipos.csv",
        encoding="utf-8",
        newline="",
    ) as archivo:
        equipos = list(csv.DictReader(archivo))
    assert len(equipos) == 2
    assert equipos[-1]["codigo"] == "TST02"
    assert (BASE_DIR / "datos" / "equipos.csv").read_text(
        encoding="utf-8"
    ).endswith("\n")

    resultado_duplicado = subprocess.run(
        [sys.executable, str(ruta_script)],
        input="\n".join(datos_equipo) + "\n",
        cwd=BASE_DIR,
        capture_output=True,
        text=True,
        check=True,
    )

    with open(
        BASE_DIR / "datos" / "equipos.csv",
        encoding="utf-8",
        newline="",
    ) as archivo:
        equipos = list(csv.DictReader(archivo))
    assert len(equipos) == 2
    assert "ya existe" in resultado_duplicado.stdout
