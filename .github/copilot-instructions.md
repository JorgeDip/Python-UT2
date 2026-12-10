# Instrucciones del proyecto

## Explicaciones y ejercicios

- Responde en español y utiliza un lenguaje claro y sencillo.
- Si el usuario pide una explicación, presenta primero la idea. No desarrolles la solución completa hasta que la solicite.
- Antes de resolver o modificar un ejercicio, revisa su enunciado, el código relacionado y la documentación del proyecto, especialmente `README.md`.
- Implementa solo lo que pide el ejercicio, con una solución legible y tan sencilla como sea posible.
- Al crear un ejercicio, actualiza `README.md` en el mismo cambio con su objetivo y las instrucciones para ejecutarlo.
- Por cada ejercicio creado, añade también un archivo de prueba en `test/bloque{numerobloque}/`, creando la carpeta si no existe. Nombra el test `ejercicio{numeroejercicio}_test.py`; la numeración del nombre corresponde al ejercicio dentro del bloque.
- No modifiques archivos ni comportamientos que no sean necesarios para la tarea.
- Evita abstracciones y dependencias nuevas salvo que sean imprescindibles.

## Python y estilo

- Usa Python 3.13.15.
- Construye rutas con `pathlib.Path`; no uses `os.path`.
- Al leer o escribir archivos de texto, especifica la codificación UTF-8 y utiliza `with`. Al trabajar con CSV, abre los archivos con `newline=""`.
- Usa nombres descriptivos y evita código repetido o difícil de entender.
- Gestiona los errores con excepciones concretas. No uses `except` genéricos, `pass` ni valores vacíos que oculten un fallo; informa claramente de los errores.

## Archivos y ejecución

- Mantén los archivos de entrada en `datos/` y guarda los resultados generados en `resultados/`.
- Construye las rutas desde la raíz del proyecto. En los scripts de `ejercicios/`, calcula esa raíz a partir de la ubicación del propio script para que funcione aunque se ejecute desde otra carpeta.
- Ejecuta los ejercicios desde la raíz del proyecto, tal como indica `README.md`.
- No sobrescribas los archivos originales de `datos/` al generar resultados. Modifícalos solo cuando el comportamiento solicitado requiera actualizar esos datos.
- Crea `resultados/` si no existe antes de guardar archivos.

## Datos y privacidad

- Utiliza datos ficticios en las pruebas y los datos de muestra.
- No incluyas claves, contraseñas, tokens ni datos personales reales en el código, las pruebas, la documentación o los resultados.
- No copies datos sensibles de archivos locales a respuestas, documentación o código.
