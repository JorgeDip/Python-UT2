import json
import math
import time
from pathlib import Path

import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter


BASE_DIR = Path(__file__).resolve().parent.parent
RUTA_EQUIPOS_CSV = BASE_DIR / "datos" / "equipos.csv"
RUTA_USUARIOS_JSON = BASE_DIR / "datos" / "usuarios.json"
RUTA_INVENTARIO_XLSX = BASE_DIR / "equipos.xlsx"
RUTA_RESULTADOS = BASE_DIR / "resultados"
RUTA_EQUIPOS_IVA = RUTA_RESULTADOS / "equipos_iva.csv"
RUTA_USUARIOS_ACTIVOS = RUTA_RESULTADOS / "usuarios_activos.csv"
RUTA_RESUMEN = RUTA_RESULTADOS / "resumen.txt"
RUTA_INFORME = RUTA_RESULTADOS / "informe.xlsx"
FILAS_BENCHMARK = 100_000


def comprobar_columnas(datos: pd.DataFrame, columnas: set[str], origen: str) -> None:
    """Comprueba que una tabla contiene las columnas necesarias."""
    faltantes = columnas.difference(datos.columns)
    if faltantes:
        raise ValueError(
            f"Faltan columnas en {origen}: {', '.join(sorted(faltantes))}"
        )


def comparar_rendimiento(datos: pd.DataFrame) -> tuple[float, float]:
    """Compara un resumen hecho con un bucle y con pandas sobre 100 000 filas."""
    repeticiones = math.ceil(FILAS_BENCHMARK / len(datos))
    muestra = pd.concat([datos] * repeticiones, ignore_index=True).iloc[
        :FILAS_BENCHMARK
    ]
    registros = list(
        muestra[["codigo", "precio"]].itertuples(index=False, name=None)
    )

    inicio = time.perf_counter()
    cantidad_bucle = 0
    total_bucle = 0.0
    equipo_mas_caro_bucle = ("", float("-inf"))
    for codigo, precio in registros:
        precio = float(precio)
        cantidad_bucle += 1
        total_bucle += precio
        if precio > equipo_mas_caro_bucle[1]:
            equipo_mas_caro_bucle = (codigo, precio)
    media_bucle = total_bucle / cantidad_bucle
    tiempo_bucle = time.perf_counter() - inicio

    inicio = time.perf_counter()
    cantidad_pandas = len(muestra)
    total_pandas = muestra["precio"].sum()
    media_pandas = muestra["precio"].mean()
    equipo_mas_caro_pandas = muestra.loc[muestra["precio"].idxmax(), "codigo"]
    tiempo_pandas = time.perf_counter() - inicio

    if (
        cantidad_bucle != cantidad_pandas
        or not math.isclose(total_bucle, total_pandas)
        or not math.isclose(media_bucle, media_pandas)
        or equipo_mas_caro_bucle[0] != equipo_mas_caro_pandas
    ):
        raise AssertionError("El bucle y pandas han producido resultados distintos.")

    return tiempo_bucle, tiempo_pandas


def analizar_csv() -> tuple[pd.DataFrame, list[str]]:
    """Resuelve los ejercicios de pandas sobre equipos y exporta sus resultados."""
    equipos = pd.read_csv(RUTA_EQUIPOS_CSV)
    comprobar_columnas(
        equipos,
        {"codigo", "marca", "modelo", "ram", "precio", "estado"},
        str(RUTA_EQUIPOS_CSV),
    )
    equipos["precio"] = pd.to_numeric(equipos["precio"], errors="raise")

    print("Primeras cinco filas:")
    print(equipos.head())
    print(f"\nCantidad de equipos: {len(equipos)}")
    print(f"Precio medio: {equipos['precio'].mean():.2f} €")
    print("Equipo más caro:")
    print(equipos.loc[equipos["precio"].idxmax()])
    print("Equipo más barato:")
    print(equipos.loc[equipos["precio"].idxmin()])
    print("\nEquipos por estado:")
    print(equipos["estado"].value_counts().to_string())
    print("\nEquipos por marca:")
    print(equipos["marca"].value_counts().to_string())
    print(f"\nRAM media: {equipos['ram'].mean():.2f} GB")

    equipos_con_iva = equipos.copy()
    equipos_con_iva["precio_iva"] = (equipos_con_iva["precio"] * 1.21).round(2)
    equipos_con_iva.to_csv(RUTA_EQUIPOS_IVA, index=False, encoding="utf-8")

    with open(RUTA_USUARIOS_JSON, encoding="utf-8") as archivo:
        usuarios = json.load(archivo)
    if not isinstance(usuarios, dict) or not isinstance(
        usuarios.get("usuarios"), list
    ):
        raise ValueError("El JSON debe contener una lista llamada 'usuarios'.")

    usuarios_activos = pd.DataFrame(usuarios["usuarios"])
    comprobar_columnas(usuarios_activos, {"nombre", "correo", "activo"}, "usuarios")
    usuarios_activos = usuarios_activos.loc[
        usuarios_activos["activo"].eq(True), ["nombre", "correo"]
    ]
    usuarios_activos.to_csv(
        RUTA_USUARIOS_ACTIVOS, index=False, encoding="utf-8"
    )

    fila_mas_cara = equipos.loc[equipos["precio"].idxmax()]
    lineas = [
        "Resumen del inventario CSV",
        f"Número de equipos: {len(equipos)}",
        f"Precio medio: {equipos['precio'].mean():.2f} €",
        f"Valor total: {equipos['precio'].sum():.2f} €",
        (
            "Equipo más caro: "
            f"{fila_mas_cara['codigo']} - {fila_mas_cara['marca']} "
            f"{fila_mas_cara['modelo']} ({fila_mas_cara['precio']:.2f} €)"
        ),
    ]

    tiempo_bucle, tiempo_pandas = comparar_rendimiento(equipos)
    lineas.extend(
        [
            "",
            f"Comparación de rendimiento ({FILAS_BENCHMARK:,} filas)",
            f"Bucle de Python: {tiempo_bucle:.6f} s",
            f"Pandas: {tiempo_pandas:.6f} s",
        ]
    )
    print(
        f"\nBenchmark ({FILAS_BENCHMARK:,} filas): "
        f"bucle {tiempo_bucle:.6f} s; pandas {tiempo_pandas:.6f} s"
    )
    return equipos, lineas


def crear_informe_excel() -> list[str]:
    """Crea el informe Excel, aplica formato y comprueba la lectura de la fórmula."""
    inventario = pd.read_excel(RUTA_INVENTARIO_XLSX)
    comprobar_columnas(inventario, {"precio", "estado"}, str(RUTA_INVENTARIO_XLSX))
    inventario["precio"] = pd.to_numeric(inventario["precio"], errors="raise")
    disponibles = inventario.loc[inventario["estado"].eq("Disponible")]
    incidencias = inventario.loc[
        inventario["estado"].astype("string").str.contains(
            "repar", case=False, na=False
        )
    ]
    resumen = pd.DataFrame(
        [
            {"Métrica": "Equipos disponibles", "Valor": len(disponibles)},
            {
                "Métrica": "Valor de equipos disponibles",
                "Valor": disponibles["precio"].sum(),
            },
        ]
    )

    with pd.ExcelWriter(RUTA_INFORME, engine="openpyxl") as escritor:
        inventario.to_excel(escritor, sheet_name="Inventario", index=False)
        resumen.to_excel(escritor, sheet_name="Resumen", index=False)
        incidencias.to_excel(escritor, sheet_name="Incidencias", index=False)

        hoja = escritor.book["Inventario"]
        cabecera = {valor: indice for indice, valor in enumerate(inventario.columns, 1)}
        columna_precio = cabecera["precio"]
        ultima_fila_datos = len(inventario) + 1
        fila_total = ultima_fila_datos + 1
        hoja.cell(row=fila_total, column=1, value="TOTAL")
        letra_precio = get_column_letter(columna_precio)
        celda_total = hoja.cell(
            row=fila_total,
            column=columna_precio,
            value=f"=SUM({letra_precio}2:{letra_precio}{ultima_fila_datos})",
        )
        celda_total.font = Font(bold=True)

        for nombre_hoja in ("Inventario", "Resumen", "Incidencias"):
            hoja_actual = escritor.book[nombre_hoja]
            hoja_actual.freeze_panes = "A2"
            for celda in hoja_actual[1]:
                celda.font = Font(bold=True, color="FFFFFF")
                celda.fill = PatternFill("solid", fgColor="1F4E78")

        for fila in range(2, fila_total + 1):
            hoja.cell(row=fila, column=columna_precio).number_format = (
                '"€"#,##0.00'
            )

    leido = pd.read_excel(RUTA_INFORME, sheet_name="Inventario")
    valor_leido = leido.iloc[-1]["precio"]
    libro = load_workbook(RUTA_INFORME, data_only=False)
    formula = libro["Inventario"].cell(
        row=fila_total, column=columna_precio
    ).value
    libro.close()

    if pd.isna(valor_leido):
        explicacion = (
            "pd.read_excel no obtiene el resultado calculado: el archivo contiene "
            "la fórmula, pero Excel aún no ha guardado un valor calculado en caché."
        )
    else:
        explicacion = (
            "pd.read_excel obtiene el resultado almacenado en caché, no el texto "
            "de la fórmula."
        )
    print(f"\nValor de equipos disponibles: {disponibles['precio'].sum():.2f} €")
    print(f"Fórmula de totales: {formula}")
    print(explicacion)
    return [
        "",
        "Informe Excel",
        f"Equipos disponibles: {len(disponibles)}",
        f"Valor de equipos disponibles: {disponibles['precio'].sum():.2f} €",
        f"Fórmula de totales: {formula}",
        explicacion,
    ]


def main() -> None:
    """Ejecuta los ejercicios de los bloques 6 y 7."""
    RUTA_RESULTADOS.mkdir(parents=True, exist_ok=True)
    _, lineas_resumen = analizar_csv()
    lineas_resumen.extend(crear_informe_excel())
    RUTA_RESUMEN.write_text("\n".join(lineas_resumen) + "\n", encoding="utf-8")
    print(f"\nResultados guardados en: {RUTA_RESULTADOS}")


if __name__ == "__main__":
    main()
