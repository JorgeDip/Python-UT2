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
        BASE_DIR / "ejercicios" / "bloque04" / "ejercicio07_menu_inventario.py"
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

    respuestas = [
        "3",
        "TST03",
        "Portatil",
        "MarcaDemo",
        "ModeloTres",
        "8",
        "500",
        "Pruebas",
        "Disponible",
        "1",
        "2",
        "TST01",
        "4",
        "TST02",
        "5",
    ]
    resultado = subprocess.run(
        [sys.executable, str(ruta_script)],
        input="\n".join(respuestas) + "\n",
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
    equipos_por_codigo = {equipo["codigo"]: equipo for equipo in equipos}

    assert len(equipos) == 3
    assert equipos_por_codigo["TST02"]["estado"] == "Baja"
    assert equipos_por_codigo["TST03"]["modelo"] == "ModeloTres"
    assert "TST03 - ModeloTres" in resultado.stdout
    assert "codigo: TST01" in resultado.stdout
