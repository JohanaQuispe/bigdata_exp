# EXP-04 · Controles de calidad y detección de defectos

**Responsable propuesto en el informe:** Mishell Arroyo.  
**Objetivo:** evaluar los controles de calidad y el rechazo de registros defectuosos.  
**Herramientas:** Python, SQL Server y ETL del proyecto.  
**Variable independiente:** cantidad de defectos introducidos.  
**Métricas:** defectos introducidos, registros rechazados, motivos y porcentaje de detección.  
**Criterio del diseño:** detectar y rechazar el 100 % de los defectos introducidos.

## Escenarios del informe

| Escenario | Dataset de prueba | Evidencia por adjuntar |
|---|---|---|
| E1 | Datos sin defectos introducidos | Log y archivo de rechazos correspondientes. |
| E2 | Copia con 50 defectos controlados | Dataset o descripción reproducible, log, rechazos y captura de ejecución. |
| E3 | Copia con 100 defectos controlados | Dataset o descripción reproducible, log, rechazos y captura de ejecución. |

**Estado de esta carpeta:** no se incluyeron aquí logs, datasets ni resultados de las pruebas de 50 y 100 defectos porque no se localizaron en la versión consultada del repositorio. Esto no determina si fueron realizadas: el equipo debe incorporar los archivos originales y sus fechas. El log de la corrida original con cero rechazos no demuestra los escenarios de defectos.

## Procedimiento

1. Buscar los resultados de la ejecución realizada: copia de datos, script de inyección, logs, `movimientos_rechazados.csv` y capturas. Agregarlos a `evidencias/` y registrar su fecha real.
2. Si es necesario repetir la prueba, usar exclusivamente copias aisladas de los datos y bases de origen y destino, autorizadas y con respaldo. **Nunca modificar la base original ni ejecutar los scripts destructivos en ella.**
3. Preparar los escenarios E1, E2 y E3 documentando exactamente cómo se introdujo cada defecto. Ejecutar el ETL real del proyecto en la copia, guardar por separado el log y el archivo de rechazos de cada escenario; pueden sobrescribirse si se usa la misma ruta de salida.
4. Comparar los defectos introducidos con los rechazados y sus motivos. Calcular porcentaje de detección únicamente con datos observados; completar `registro.csv` y agregar capturas auténticas.
5. Si no hay tiempo o no se cuenta con un entorno seguro, dejar los resultados sin evidencia como **pendientes de verificación**, tanto aquí como en el informe.

## Código de este experimento

No se localizó un script original independiente que prepare y ejecute las pruebas de 50 y 100 defectos. El informe describe la prueba mediante el ETL del proyecto; no se ha creado ni presentado un programa distinto como si fuera el utilizado. Adjuntar aquí el notebook o script original de la prueba, si el equipo lo conserva.

## Notebook de revisión

Abre `EXP-04_Calidad.ipynb` en Jupyter desde esta carpeta y ejecuta sus celdas en orden. Es un notebook nuevo para revisar las evidencias o calcular a partir de datos reales; **no es el notebook original de la ejecución ni acredita por sí mismo una nueva prueba**.
