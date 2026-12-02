# EXP-02 · Validación de indicadores KPI

**Responsable propuesto en el informe:** Leoneld Sotelo.  
**Objetivo:** contrastar los indicadores calculados independientemente con los resultados del ETL, consultas al datamart y/o Power BI para el mismo conjunto de datos y periodo.  
**Herramientas:** Python, SQL Server y Power BI.  
**Métrica:** diferencia absoluta entre resultados comparables.  
**Criterio del diseño:** diferencia absoluta ≤ 0,01, considerando unidades y redondeo.

## Evidencia disponible

`evidencias/kpis_20261023.json` es copia del resultado guardado del cálculo independiente, con fecha de verificación 23/10/2026. Incluye, por ejemplo, TPP 3,868701, rotación 0,9775, 5 348 registros y 297 anomalías. El JSON acredita los valores guardados por ese cálculo; **no demuestra por sí mismo la comparación con SQL Server o Power BI**.

Fuente original: [kpis.json en el commit consultado](https://github.com/JohanaQuispe/UNITY_PERU_SAC/blob/01df52f643e26e6b8287e734aa174debce1c9d4c/analisis/salidas/kpis.json).

## Escenarios

- E1: cálculo independiente mediante Python.
- E2: indicadores obtenidos mediante el ETL.
- E3: validación mediante consultas al datamart en SQL Server.

## Procedimiento

1. Abrir el JSON incluido y conservar el archivo original.
2. Obtener los valores correspondientes de los escenarios E2 y E3 del mismo corte y con las mismas reglas. Guardar capturas de las consultas y resultados, y/o las salidas verificables, en `evidencias/`.
3. Completar una fila de `registro.csv` por KPI, unidades y fuente. Calcular la diferencia a partir de los valores realmente observados. Si un valor del dashboard se muestra redondeado, conservar su precisión y aclarar la comparación.
4. Si se ejecuta `analisis/calcular_kpis.py` de nuevo, hacerlo en una copia aislada: reescribe el JSON y puede regenerar CSV de `powerbi/respaldo/`. Registrar fecha, configuración y capturas de la ejecución nueva por separado.

## Código de este experimento

En `codigo_original/calcular_kpis.py` se incluye una copia sin modificar del archivo original `analisis/calcular_kpis.py` de Unity. Es una copia para consulta: depende de las rutas y archivos del proyecto y no está preparada para ejecutarse aislada desde esta carpeta. Para replicar, usar una copia segura del proyecto completo, siguiendo el procedimiento anterior.

## Notebook de revisión

Abre `EXP-02_KPI.ipynb` en Jupyter desde esta carpeta y ejecuta sus celdas en orden. Es un notebook nuevo para revisar las evidencias o calcular a partir de datos reales; **no es el notebook original de la ejecución ni acredita por sí mismo una nueva prueba**.
