# ¿Prometerías 50 cierres en cuatro semanas?

Con el historial de pandas, **me comprometería con 40 y dejaría 50 como objetivo interno**. Para 40, el modelo alcanza la meta en el 88.1 % de las simulaciones. Para 50, la proporción baja a 57.7 %. La decisión corresponde a un ejercicio de planificación retrospectiva.

## La semana que cambia la lectura

Las primeras doce semanas suman 134 incidencias completadas. Con ese historial, la mediana estimada para las cuatro siguientes fue de 44. En realidad se cerraron **75**. Las dos últimas semanas aportaron 23 cada una, más que cualquiera de las doce de entrenamiento. Antes de usar el pronóstico en una reunión, preguntaría si hubo una campaña de limpieza de pendientes o un cambio de capacidad.

| Horizonte de cuatro semanas | Meta de 40 | Meta de 50 | Meta de 60 |
|---|---:|---:|---:|
| Estimación con las primeras 12 semanas | 71.6 % | 27.6 % | 4.6 % |
| Estimación con las 16 semanas | 88.1 % | 57.7 % | 24.9 % |

En la siguiente planeación separaría las incidencias antiguas de las recién recibidas. La mediana entre apertura y cierre fue de 14.4 días, pero el percentil 85 llegó a 361.2. Es tiempo transcurrido desde que alguien abrió la incidencia. GitHub no indica aquí cuándo se empezó a trabajar en ella.

## Cómo repetir el cálculo

La [consulta de GitHub](https://github.com/pandas-dev/pandas/issues?q=is%3Aissue%20is%3Aclosed%20closed%3A2025-01-06..2025-04-27) cubre 16 semanas completas en UTC. La [captura](cierres.csv) conserva únicamente número, fechas y motivo. De 215 cierres se excluyeron cinco marcados como no planeados y un duplicado. Una incidencia completada tampoco equivale necesariamente a una funcionalidad liberada.

Desde esta carpeta, `python flujo.py` toma cuatro semanas con reemplazo en cada una de 20,000 simulaciones y genera [los resultados](capacidad.csv). El supuesto de semanas intercambiables explica parte del riesgo de extrapolar ante una tendencia. La prueba temporal tiene un solo periodo de validación. Los porcentajes describen la simulación y no garantizan fechas futuras.

Los cuatro campos se obtienen con GitHub CLI. La consulta actual puede cambiar si se reabren incidencias.

```sh
gh api --paginate -X GET search/issues -f 'q=repo:pandas-dev/pandas is:issue is:closed closed:2025-01-06..2025-04-27' -f sort=created -f order=asc -f per_page=100 --jq '.items[] | [.number,.created_at,.closed_at,.state_reason] | @csv'
```
