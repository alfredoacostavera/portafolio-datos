# Ventas y rentabilidad con Power BI

El informe compara los primeros nueve meses de 2022 y 2023 en 50 tiendas ficticias de México. El diccionario de Maven Toys expresa los importes en dólares estadounidenses. La meta de 15 % de crecimiento es un supuesto.

## Abrir el proyecto

1. Descomprime la descarga completa en una carpeta corta y conserva juntos Ventas.pbip, Ventas.Report y Ventas.SemanticModel.
2. Abre Ventas.pbip en Power BI Desktop con soporte para proyectos PBIP e informes PBIR. Si tu versión lo requiere, activa esas opciones de vista previa y reinicia la aplicación.
3. Selecciona **Actualizar** para cargar las 90 filas incorporadas en Power Query. No necesitas credenciales ni rutas externas.
4. En **Ventas y presupuesto**, selecciona Electrónica y revisa el cambio frente a la meta. En **Rentabilidad por categoría**, aplica el mismo filtro para comparar la utilidad con el año anterior. Los filtros son independientes por página.
5. Quita los filtros para recuperar los totales de la cadena.

La [vista web](https://alfredoacostavera.github.io/#01-ventas) permite explorar los mismos datos y cambiar la meta sin instalar Power BI. La web usa sus propios gráficos. El proyecto de escritorio mantiene la meta en 15 % mediante la medida Presupuesto.

## Controles de referencia

| Indicador | Cadena | Electrónica |
|---|---:|---:|
| Ventas de 2022 | $5,320,115.85 | $1,117,477.73 |
| Ventas de 2023 | $6,962,074.27 | $806,312.06 |
| Utilidad bruta de 2023 | $1,824,242 | $327,030 |
| Cambio en la utilidad | +$252,205 | −$210,260 |
| Margen de 2023 | 26.2 % | 40.6 % |

El margen divide la suma de la utilidad entre la suma de los ingresos. Promediar los porcentajes de las categorías daría el mismo peso a líneas de tamaños distintos.

## Modelo y actualización

El modelo de importación incluye una tabla de siete columnas y 17 medidas DAX. Cada fila representa un mes y una categoría. La columna Orden determina el orden cronológico de los nombres de mes. La consulta transforma el CSV codificado en Base64 con configuración regional en-US para conservar los decimales.

En el repositorio, ejecuta `python preparar.py` y después `python actualizar_bi.py` en la carpeta 01-ventas para reconstruir el origen incorporado y la descarga. La plantilla consulta.pq recibe los datos de mensual.csv durante ese proceso. Si cambian los periodos o las categorías, revisa las reglas antes de reutilizar el modelo.

Se verificaron las definiciones con los esquemas de Microsoft y se leyó el modelo con Analysis Services. Se conciliaron los datos y cálculos de referencia con Excel. Queda pendiente probar la actualización, las medidas y los gráficos en Power BI Desktop.

[Datos de Maven Analytics](https://mavenanalytics.io/data-playground/mexico-toy-sales) y [documentación de proyectos de Power BI](https://learn.microsoft.com/es-es/power-bi/developer/projects/projects-overview).
