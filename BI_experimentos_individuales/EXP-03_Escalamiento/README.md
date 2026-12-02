# EXP-03 · Escalamiento del procesamiento BI

**Responsable propuesto en el informe:** Camila Montalvo.  
**Objetivo:** comparar el tiempo de procesamiento y la estabilidad de indicadores al incrementar el volumen.  
**Herramienta:** Python, `analisis/benchmark_escalamiento.py`.  
**Variable independiente:** escala de los movimientos.  
**Métricas:** mediana, mínimo, máximo, throughput, TPP y rotación.  
**Escenarios:** ×1, ×5 y ×10; siete repeticiones por escala en la ejecución registrada.

## Evidencia disponible

`evidencias/benchmark_20261023.json` es una copia del resultado del 23/10/2026. Registra:

| Escala | Movimientos | Mediana | TPP | Rotación |
|---|---:|---:|---:|---:|
| ×1 | 5 348 | 0,002 s | 3,8687 | 0,9775 |
| ×5 | 26 740 | 0,013 s | 3,8687 | 0,9775 |
| ×10 | 53 480 | 0,026 s | 3,8687 | 0,9775 |

La ejecución corresponde a copias independientes del histórico procesadas en memoria. No mide la extracción ni la escritura completa en SQL Server y no demuestra rendimiento en producción. Las capturas de la ejecución, si existen, deben añadirse por separado.

Fuente: [benchmark JSON en el commit consultado](https://github.com/JohanaQuispe/UNITY_PERU_SAC/blob/01df52f643e26e6b8287e734aa174debce1c9d4c/analisis/salidas/benchmark_escalamiento.json).

## Procedimiento para una ejecución nueva

1. Crear una copia aislada del proyecto con `analisis/benchmark_escalamiento.py` y `powerbi/respaldo/Fact_Movimiento.csv`. En el proyecto original el script sobrescribe `analisis/salidas/benchmark_escalamiento.json`; no ejecutar allí sin copia de seguridad.
2. Desde la raíz de esa copia, ejecutar:

```powershell
python analisis/benchmark_escalamiento.py 7
```

3. Tomar una captura de la consola y copiar el nuevo `analisis/salidas/benchmark_escalamiento.json` a `evidencias/` con un nombre que incluya la fecha de la ejecución nueva.
4. Comparar las tres escalas y completar `registro.csv`; no copiar los tiempos anteriores como si fueran nuevos. Explicar que el volumen se genera por replicación y que la medición es en memoria.

## Código de este experimento

En `codigo_original/benchmark_escalamiento.py` se incluye una copia sin modificar del archivo original `analisis/benchmark_escalamiento.py` de Unity. Es una copia para consulta: depende de las rutas y archivos del proyecto y no está preparada para ejecutarse aislada desde esta carpeta. Para replicar, usar una copia segura del proyecto completo, siguiendo el procedimiento anterior.

## Notebook de revisión

Abre `EXP-03_Escalamiento.ipynb` en Jupyter desde esta carpeta y ejecuta sus celdas en orden. Es un notebook nuevo para revisar las evidencias o calcular a partir de datos reales; **no es el notebook original de la ejecución ni acredita por sí mismo una nueva prueba**.
