# UT2: Gestión y análisis de datos con Python

Proyecto de la segunda unidad de Python del ciclo de Desarrollo de Aplicaciones
Web (DAW).

El objetivo de esta unidad es aprender a trabajar con datos durante todo su
ciclo de vida:

- **Guardar** datos en archivos.
- **Recuperar** información desde archivos CSV y Excel.
- **Limpiar** datos y corregir problemas de formato, tipos o valores ausentes.
- **Transformar** la información para adaptarla a las necesidades del análisis.
- **Analizar** los datos mediante filtros, agrupaciones y métricas.

El aprendizaje comienza con ejercicios sencillos de Python y evoluciona hacia
la construcción de un flujo ETL:

1. **Extract**: extraer los datos desde un archivo.
2. **Transform**: limpiar y transformar la información.
3. **Load**: guardar los resultados en un nuevo archivo.

## Requisitos

- Python 3.13.15.
- `pip`.
- PowerShell en Windows.

Las dependencias del proyecto están definidas en
[`requirements.txt`](requirements.txt) e incluyen `pandas`, `numpy` y
`openpyxl`.

## Puesta en marcha

### 1. Crear el entorno virtual

Abre PowerShell en la carpeta raíz del proyecto y ejecuta:

```powershell
py -3.13 -m venv .venv
```

### 2. Activar el entorno virtual

```powershell
.\.venv\Scripts\Activate.ps1
```

Cuando el entorno esté activo, aparecerá `(.venv)` al principio de la línea de
comandos.

Si PowerShell no permite ejecutar el script de activación, se puede utilizar
directamente el intérprete del entorno virtual:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 3. Instalar las dependencias

Con el entorno virtual activado:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Desactivar el entorno virtual

Cuando termines de trabajar:

```powershell
deactivate
```

## Estructura del proyecto

```text
UT2/
├── .github/
│   └── copilot-instructions.md  # Instrucciones del proyecto
├── .venv/                       # Entorno virtual local
├── .vscode/
│   └── settings.json            # Configuración de VS Code
├── datos/
│   ├── equipos.csv              # Datos de entrada en formato CSV
│   ├── equipos_prueba.csv       # Filas válidas y precios no válidos
│   └── usuarios.txt             # Registro de usuarios
├── ejercicios/
│   ├── bloque00/
│   │   └── ejercicio01_hola.py
│   ├── bloque02/
│   │   ├── ejercicio01_registro_usuarios.py
│   │   ├── ejercicio02_listado_usuarios.py
│   │   ├── ejercicio03_conteo_departamentos.py
│   │   └── ejercicio04_minilogger.py
│   ├── bloque03/
│   │   ├── ejercicio01_explorador.py
│   │   ├── ejercicio02_buscar_por_extension.py
│   │   └── ejercicio03_organizar_por_extension.py
│   ├── bloque04/
│   │   ├── ejercicio01_equipos_disponibles.py
│   │   ├── ejercicio02_equipos_mas_de_500.py
│   │   ├── ejercicio03_total_inventario.py
│   │   ├── ejercicio04_anadir_equipo.py
│   │   ├── ejercicio05_validar_precios.py
│   │   ├── ejercicio06_buscar_equipo.py
│   │   └── ejercicio07_menu_inventario.py
│   ├── bloque05/
│   │   ├── ejercicio01_usuarios_activos.py
│   │   ├── ejercicio02_anadir_usuario.py
│   │   ├── ejercicio03_csv_a_json.py
│   │   ├── ejercicio04_api_usuarios.py
│   │   └── ejercicio05_menu_usuarios.py
│   └── bloque06_07.py             # Prácticas de pandas y Excel
├── test/
│   ├── bloque00/
│   │   └── ejercicio01_test.py
│   ├── bloque02/
│   │   ├── ejercicio01_test.py
│   │   ├── ejercicio02_test.py
│   │   ├── ejercicio03_test.py
│   │   └── ejercicio04_test.py
│   ├── bloque03/
│   │   ├── ejercicio01_test.py
│   │   ├── ejercicio02_test.py
│   │   └── ejercicio03_test.py
│   ├── bloque04/
│   │   ├── ejercicio01_test.py
│   │   ├── ejercicio02_test.py
│   │   ├── ejercicio03_test.py
│   │   ├── ejercicio04_test.py
│   │   ├── ejercicio05_test.py
│   │   ├── ejercicio06_test.py
│   │   └── ejercicio07_test.py
│   └── bloque05/
│       ├── ejercicio01_test.py
│       ├── ejercicio02_test.py
│       ├── ejercicio03_test.py
│       ├── ejercicio04_test.py
│       └── ejercicio05_test.py
├── resultados/                  # Archivos generados durante el análisis
├── equipos.xlsx                 # Datos de entrada en formato Excel
├── requirements.txt             # Dependencias del proyecto
├── .env                         # Variables de entorno locales
├── .gitignore                   # Archivos excluidos del control de versiones
└── README.md                    # Documentación del proyecto
```

## Ejercicios disponibles

Ejecuta los programas desde la carpeta raíz del proyecto:

```powershell
python ejercicios/bloque00/ejercicio01_hola.py
python ejercicios/bloque02/ejercicio01_registro_usuarios.py
python ejercicios/bloque02/ejercicio02_listado_usuarios.py
python ejercicios/bloque02/ejercicio03_conteo_departamentos.py
python ejercicios/bloque02/ejercicio04_minilogger.py
python ejercicios/bloque03/ejercicio01_explorador.py
python ejercicios/bloque03/ejercicio02_buscar_por_extension.py
python ejercicios/bloque03/ejercicio03_organizar_por_extension.py
python ejercicios/bloque04/ejercicio01_equipos_disponibles.py
python ejercicios/bloque04/ejercicio02_equipos_mas_de_500.py
python ejercicios/bloque04/ejercicio03_total_inventario.py
python ejercicios/bloque04/ejercicio04_anadir_equipo.py
python ejercicios/bloque04/ejercicio05_validar_precios.py
python ejercicios/bloque04/ejercicio06_buscar_equipo.py
python ejercicios/bloque04/ejercicio07_menu_inventario.py
python ejercicios/bloque05/ejercicio01_usuarios_activos.py
python ejercicios/bloque05/ejercicio02_anadir_usuario.py
python ejercicios/bloque05/ejercicio03_csv_a_json.py
python ejercicios/bloque05/ejercicio04_api_usuarios.py
python ejercicios/bloque05/ejercicio05_menu_usuarios.py
python ejercicios/bloque06_07.py
```

Las carpetas `bloque00/`, `bloque02/`, `bloque03/`, `bloque04/` y `bloque05/`
agrupan ejercicios y tests según el bloque. El ejercicio de los bloques 6 y 7
se concentra en `ejercicios/bloque06_07.py` para reducir archivos. La
numeración del nombre del ejercicio indica su orden dentro de ese bloque. Los
ejercicios que usan archivos
del proyecto calculan la ruta raíz con `pathlib.Path`; los ejercicios de los
bloques 03, 04 y 05 pueden ejecutarse desde cualquier directorio.

### Ejecutar todos los tests

Desde la carpeta raíz del proyecto:

```powershell
Get-ChildItem .\test -Recurse -Filter "*_test.py" | ForEach-Object {
    python $_.FullName
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
}
```

- `ejercicio01_hola.py` muestra la ruta del intérprete de Python en uso.
- `ejercicio01_registro_usuarios.py` pide el nombre y el departamento y añade
  el registro a `datos/usuarios.txt`, sin borrar los anteriores.
- `ejercicio02_listado_usuarios.py` lee `datos/usuarios.txt`, muestra los
  usuarios numerados y calcula el total registrado.
- `ejercicio03_conteo_departamentos.py` separa los campos con `split(";")` y
  cuenta con un diccionario cuántos usuarios hay en cada departamento. Si no
  existe `datos/usuarios.txt`, finaliza mostrando un error.
- `ejercicio04_minilogger.py` crea la carpeta `resultados/` si no existe y
  añade a `resultados/app.log` una línea con la fecha, el nivel `INFO` y el
  mensaje de inicio de la aplicación. Cada ejecución añade una nueva línea sin
  borrar los registros anteriores.
- `ejercicio01_explorador.py` crea `datos/` si no existe, muestra el nombre,
  la extensión y el tamaño en KB de cada archivo, calcula cuántos archivos hay
  e indica cuál es el más grande.
- `ejercicio02_buscar_por_extension.py` pide una extensión `.csv` o `.json` y
  lista los archivos coincidentes en `datos/` usando `glob()`. Si no encuentra
  ninguno, informa al usuario. Usa `BASE_DIR` para localizar `datos/` aunque se
  ejecute desde otra carpeta.
- `ejercicio03_organizar_por_extension.py` crea `resultados/csv/`,
  `resultados/json/` y `resultados/txt/`, y copia a cada carpeta los archivos
  de la extensión correspondiente, sin definir funciones. Si ya existe un
  archivo con el mismo nombre, muestra un aviso y `shutil.copy()` lo sobrescribe.
- `ejercicio01_equipos_disponibles.py` utiliza funciones para leer el
  inventario con `csv.DictReader` y mostrar los equipos cuyo estado es
  `Disponible`.
- `ejercicio02_equipos_mas_de_500.py` utiliza funciones para convertir los
  precios a `float` y mostrar los equipos cuyo precio supera los 500 €.
- `ejercicio03_total_inventario.py` utiliza funciones para calcular el valor
  total usando las filas con precio válido e informar de las que no puede
  sumar.
- `ejercicio04_anadir_equipo.py` utiliza funciones para solicitar y validar
  los datos, comprobar que el código no esté repetido y añadirlo con
  `csv.DictWriter` en modo `a`.
- `ejercicio05_validar_precios.py` utiliza funciones para probar la lectura
  de precios válidos, vacíos y escritos como texto en
  `datos/equipos_prueba.csv`.
- `ejercicio06_buscar_equipo.py` utiliza funciones para buscar un código
  solicitado y mostrar todos los datos del equipo si existe.
- `ejercicio07_menu_inventario.py` organiza en funciones las operaciones de
  listar, buscar, añadir y dar de baja equipos. Al añadir conserva las filas;
  al dar de baja cambia el estado a `Baja` y reescribe el inventario para
  guardar el cambio. Cada ejercicio se inicia desde su función `main()`.
- `ejercicio01_usuarios_activos.py` crea `datos/usuarios.json` con cuatro
  usuarios ficticios y muestra solo los que están activos.
- `ejercicio02_anadir_usuario.py` lee `datos/usuarios.json`, solicita un
  usuario nuevo y lo guarda sin perder los registros existentes.
- `ejercicio03_csv_a_json.py` convierte `datos/equipos.csv` en
  `resultados/inventario.json`; omite las filas cuyos valores numéricos no sean
  válidos.
- `ejercicio04_api_usuarios.py` consulta JSONPlaceholder y guarda la respuesta
  en `datos/usuarios_remotos.json`; si falla la conexión, intenta mostrar la
  copia local.
- `ejercicio05_menu_usuarios.py` permite consultar, añadir y desactivar
  usuarios, e importarlos desde JSONPlaceholder sin repetir correos.
- `bloque06_07.py` resuelve en un único programa las prácticas de pandas y
  Excel: analiza el inventario CSV, exporta equipos con IVA y usuarios activos,
  compara el rendimiento de un bucle y pandas con 100 000 filas, y genera un
  informe Excel con resumen, incidencias, formato y una fórmula de totales.
  Guarda los resultados en `resultados/` y utiliza el inventario ya disponible
  en `equipos.xlsx`.

## Datos de ejemplo

Los archivos `datos/equipos.csv` y `equipos.xlsx` contienen información de un
inventario de equipos informáticos. Sus campos incluyen:

- Código del equipo.
- Tipo de dispositivo.
- Marca y modelo.
- Memoria RAM.
- Precio.
- Departamento.
- Estado del equipo.

Estos datos permiten practicar operaciones como:

- Filtrar equipos por departamento o estado.
- Calcular precios medios.
- Contar equipos disponibles o en uso.
- Agrupar información por marca o departamento.
- Exportar los resultados de un análisis.

## Flujo de trabajo recomendado

1. Mantener los archivos originales en `datos/`.
2. Leer los datos con `pandas`.
3. Revisar los tipos de datos, valores ausentes y duplicados.
4. Aplicar las transformaciones necesarias.
5. Analizar la información obtenida.
6. Guardar los resultados en `resultados/`.

La carpeta `.venv/` contiene únicamente el entorno virtual local y no debe
modificarse manualmente. Las carpetas `.venv/` y `resultados/` están excluidas
del control de versiones mediante `.gitignore`.
