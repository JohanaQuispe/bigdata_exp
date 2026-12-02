# EXP-01 · Rendimiento y completitud del ETL

**Responsable propuesto en el informe:** Johana Quispe.  
**Objetivo:** evaluar el tiempo, la completitud y los rechazos del proceso ETL.  
**Herramientas:** Python y SQL Server.  
**Datos:** movimientos de inventario y cuatro fuentes del proyecto.  
**Métricas:** duración, registros leídos/cargados/rechazados y completitud.  
**Criterios del diseño:** duración ≤ 5 minutos y completitud ≥ 98 %.

## Evidencia disponible

`evidencias/etl_log_20261013_181037.json` es una copia del log de la ejecución registrada el 13/10/2026 18:10:37 en el repositorio. Contiene 5 348 movimientos de origen, 5 348 cargados, 0 rechazados, 100 % de completitud, 0,4 s de extracción y 14,2 s de transformación y carga. La conciliación del propio ETL figura como correcta. **No es evidencia de las pruebas del 25 % y 50 %.**

Fuente original: [log del ETL en el commit consultado](https://github.com/JohanaQuispe/UNITY_PERU_SAC/blob/01df52f643e26e6b8287e734aa174debce1c9d4c/logs/etl_log_20261013_181037.json).

## Escenarios y evidencia

El informe plantea 25 %, 50 % y 100 % de los datos. El log incluido corresponde a la corrida documentada de 5 348 movimientos. Para cada otro escenario, adjuntar su propio log, configuración, fecha, captura y cantidad de registros, si existe. Sin esos archivos, el resultado del escenario queda pendiente de documentar; no deducir tiempos ni porcentajes a partir de la corrida completa.

## Procedimiento para una nueva ejecución

1. Preparar una copia aislada de las bases y fuentes. Seguir `REPLICACION_BI.pdf` y configurar las variables `OLTP_URL` y `DM_URL` para el entorno de prueba autorizado.
2. Conservar el log anterior y ejecutar el ETL en el entorno de prueba. Registrar el comando, fecha y configuración sin mostrar credenciales.
3. Guardar la salida de consola, el log generado y una captura auténtica en `evidencias/`. Completar `registro.csv` con cada medición real.
4. Si se prueban porcentajes diferentes, crear y documentar un dataset de prueba válido para cada escenario; no usar el log completo como evidencia de esas pruebas.

**Precaución:** los scripts de creación pueden eliminar o recrear bases. No ejecutarlos sobre bases con información que se deba conservar.

## Código de este experimento

En `codigo_original/etl_almacen_unity.py` se incluye una copia sin modificar del archivo original `etl/etl_almacen_unity.py` de Unity. Es una copia para consulta: depende de las rutas y archivos del proyecto y no está preparada para ejecutarse aislada desde esta carpeta. Para replicar, usar una copia segura del proyecto completo, siguiendo el procedimiento anterior.

## Notebook de revisión

Abre `EXP-01_ETL.ipynb` en Jupyter desde esta carpeta y ejecuta sus celdas en orden. Es un notebook nuevo para revisar las evidencias o calcular a partir de datos reales; **no es el notebook original de la ejecución ni acredita por sí mismo una nueva prueba**.
