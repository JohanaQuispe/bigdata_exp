# EXP-05 · Funcionamiento y rendimiento del dashboard Power BI

**Responsable propuesto en el informe:** Diego Cordova.  
**Objetivo:** comprobar el funcionamiento de las tres vistas, la consistencia de KPI y los tiempos de respuesta.  
**Herramientas:** Power BI Desktop, dashboard del proyecto y Analizador de rendimiento.  
**Métricas:** tiempos registrados en milisegundos y diferencia entre los KPI y los valores de referencia.  
**Criterio:** contraste con el requisito RNF-01 del informe y con las reglas y el corte de datos empleados.

## Evidencia disponible

En `evidencias/` se incluyen copias sin modificación de las tres imágenes del repositorio: `fig09_dashboard_gerencial.png`, `fig10_dashboard_operativa.png` y `fig11_dashboard_proyectos.png`. Son imágenes existentes de las vistas; **no muestran por sí solas una medición de tiempo ni permiten calcular un p95**. Los archivos originales están en [evidencias](https://github.com/JohanaQuispe/UNITY_PERU_SAC/tree/01df52f643e26e6b8287e734aa174debce1c9d4c/evidencias).

| Escenario | Vista | Evidencia visual incluida |
|---|---|---|
| E1 | Gerencial | `evidencias/fig09_dashboard_gerencial.png` |
| E2 | Operativa | `evidencias/fig10_dashboard_operativa.png` |
| E3 | Proyectos | `evidencias/fig11_dashboard_proyectos.png` |

## Obtener mediciones adicionales

1. Abrir `powerbi/Dashboard_Almacen_BI.pbix` en Power BI Desktop en un entorno autorizado; no cambiar la fuente ni actualizar los datos sin confirmar conexiones y permisos.
2. Abrir **Vista → Analizador de rendimiento**, iniciar el registro y registrar los tiempos al actualizar el visual o aplicar los filtros. Guardar capturas auténticas y exportar los datos cuando la versión de Power BI lo permita.
3. Para calcular el p95 de un visual, realizar y registrar varias mediciones comparables del **mismo visual**, tipo de duración, condiciones y filtros. No combinar visuales o tiempos distintos. Indicar número de mediciones y método; no inferir un p95 a partir de una sola medición.
4. Completar `mediciones.csv` con los tiempos realmente observados. Las columnas se separan con punto y coma; el tiempo debe ser numérico en milisegundos. El archivo de plantilla está vacío.
5. Para obtener un cálculo descriptivo de p95 por vista, visual y tipo de duración mediante el método nearest-rank, ejecutar desde esta carpeta:

```powershell
python calcular_p95.py mediciones.csv
```

El programa crea `p95_calculado.csv` en la misma carpeta, sin sobrescribir un resultado previo. Adjuntar también las capturas/exportaciones originales. El programa no ejecuta Power BI, no mide tiempos y no acredita el p95 del informe anterior: solo calcula sobre la información que el equipo introduzca.

Si no hay mediciones suficientes o no existe el registro anterior, mantener la afirmación del p95 como **pendiente de verificación** en el informe.

## Código de este experimento

`calcular_p95.py` es una herramienta auxiliar independiente que calcula el percentil a partir de mediciones reales que introduzca el equipo. No es el código original del dashboard, no obtiene tiempos de Power BI ni prueba que exista una medición previa. La prueba se realiza con el dashboard y el Analizador de rendimiento.

## Notebook de revisión

Abre `EXP-05_PowerBI.ipynb` en Jupyter desde esta carpeta y ejecuta sus celdas en orden. Es un notebook nuevo para revisar las evidencias o calcular a partir de datos reales; **no es el notebook original de la ejecución ni acredita por sí mismo una nueva prueba**.
