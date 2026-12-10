import csv
import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent.parent
RUTA_CSV = BASE_DIR / "datos" / "equipos.csv"
RUTA_JSON = BASE_DIR / "resultados" / "inventario.json"
CAMPOS = (
    "codigo",
    "dispositivo",
    "marca",
    "modelo",
    "ram",
    "precio",
    "departamento",
    "estado",
)


def convertir_fila(fila: dict[str, str | None]) -> dict[str, object]:
    """Convierte RAM y precio a números y conserva el resto de campos."""
    valores: dict[str, str] = {}
    for campo in CAMPOS:
        valor = fila.get(campo)
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError(f"falta el valor de '{campo}'")
        valores[campo] = valor.strip()

    equipo: dict[str, object] = {
        campo: valores[campo]
        for campo in CAMPOS
        if campo not in {"ram", "precio"}
    }
    equipo["ram"] = int(valores["ram"])
    equipo["precio"] = float(valores["precio"])
    return equipo


def convertir_csv_a_json(ruta_csv: Path, ruta_json: Path) -> None:
    """Convierte las filas válidas del inventario y avisa por las incorrectas."""
    equipos: list[dict[str, object]] = []

    try:
        with open(ruta_csv, encoding="utf-8", newline="") as archivo:
            lector = csv.DictReader(archivo)
            if lector.fieldnames is None or not set(CAMPOS).issubset(
                lector.fieldnames
            ):
                print("El CSV no contiene todas las columnas esperadas.")
                return

            for numero_linea, fila in enumerate(lector, start=2):
                try:
                    equipos.append(convertir_fila(fila))
                except (KeyError, TypeError, ValueError) as error:
                    print(f"Fila {numero_linea} omitida: dato no válido ({error}).")
    except FileNotFoundError:
        print(f"No se encontró el archivo CSV: {ruta_csv}")
        return

    ruta_json.parent.mkdir(parents=True, exist_ok=True)
    with open(ruta_json, "w", encoding="utf-8") as archivo:
        json.dump({"equipos": equipos}, archivo, indent=4, ensure_ascii=False)

    print(f"Inventario guardado en: {ruta_json}")


def main() -> None:
    """Ejecuta la conversión del inventario."""
    convertir_csv_a_json(RUTA_CSV, RUTA_JSON)


if __name__ == "__main__":
    main()
