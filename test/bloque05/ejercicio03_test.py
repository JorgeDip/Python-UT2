import csv
import importlib.util
import json
import tempfile
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path


RAIZ_PROYECTO = Path(__file__).resolve().parent.parent.parent
RUTA_SCRIPT = (
    RAIZ_PROYECTO / "ejercicios" / "bloque05" / "ejercicio03_csv_a_json.py"
)
ESPECIFICACION = importlib.util.spec_from_file_location("csv_a_json", RUTA_SCRIPT)
modulo = importlib.util.module_from_spec(ESPECIFICACION)
ESPECIFICACION.loader.exec_module(modulo)

with tempfile.TemporaryDirectory() as carpeta_temporal:
    BASE_DIR = Path(carpeta_temporal)
    ruta_csv = BASE_DIR / "entrada.csv"
    ruta_json = BASE_DIR / "resultados" / "inventario.json"
    with open(ruta_csv, "w", encoding="utf-8", newline="") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=modulo.CAMPOS)
        escritor.writeheader()
        escritor.writerow(
            {
                "codigo": "TST01",
                "dispositivo": "Portátil",
                "marca": "MarcaDemo",
                "modelo": "ModeloUno",
                "ram": "16",
                "precio": "750.5",
                "departamento": "Pruebas",
                "estado": "Disponible",
            }
        )
        escritor.writerow(
            {
                "codigo": "TST02",
                "dispositivo": "Sobremesa",
                "marca": "MarcaDemo",
                "modelo": "ModeloDos",
                "ram": "no válido",
                "precio": "500",
                "departamento": "Pruebas",
                "estado": "Disponible",
            }
        )

    salida = StringIO()
    with redirect_stdout(salida):
        modulo.convertir_csv_a_json(ruta_csv, ruta_json)
    equipos = json.loads(ruta_json.read_text(encoding="utf-8"))["equipos"]

    assert len(equipos) == 1
    assert equipos[0]["ram"] == 16
    assert equipos[0]["precio"] == 750.5
    assert equipos[0]["codigo"] == "TST01"
    assert "Fila 3 omitida" in salida.getvalue()
