# La carga cuadraba y faltaba una tienda

Una cadena ficticia envía un consolidado al cierre de cada día. En la primera versión, una tienda podía faltar sin disparar la conciliación. Si el archivo y su total de control venían del mismo origen incompleto, ambos coincidían. Incluso una carga vacía pasaba con un total de cero.

**Decisión de liberación.** Rechazar la versión 1. La versión 2 puede pasar a un piloto de dos tiendas. Para desplegarla en toda la cadena falta validar el padrón con Operaciones y probar la recuperación tras una interrupción.

## Del requisito a la evidencia

| ID | Condición de aceptación | Pruebas | Responsable |
|---|---|---|---|
| R1 | Cada venta aparece una sola vez | T02 | Ingeniería de datos |
| R2 | Solo reportan tiendas registradas | T03 | Operaciones |
| R3 | Se tolera como máximo un centavo de diferencia | T01, T04, T05, T08 | Finanzas |
| R4 | Cada tienda activa envía su cierre | T06, T07, T08 | Operaciones |

En [la revisión de código](aceptacion.py) se puede reproducir el defecto al verificar únicamente la diferencia entre tiendas observadas y autorizadas. La corrección verifica también la diferencia inversa. Para el piloto se presupone que ambas sucursales venden cada día. Una tienda sin ventas necesita una declaración de cierre independiente antes de ampliar el alcance.

**Resultado de las pruebas.** Los casos T06, T07 y T08 fallaron en la primera versión. Los ocho escenarios pasaron en la segunda. T08 ya rechazaba el lote por importe, pero perdía el diagnóstico del faltante. La prueba exige reportar ambos motivos. Ejecuta `python aceptacion.py` y revisa la [bitácora de las dos versiones](evidencia.csv).

## Procedimiento ETVX para el piloto

| Etapa | Trabajo y evidencia |
|---|---|
| Entrada | Congelar el padrón del día, el lote, el total y la versión de las reglas. |
| Tarea | Ejecutar las reglas R1 a R4 y poner en cuarentena los lotes con incidencias. |
| Verificación | Finanzas contrasta el total con el cierre independiente. QA reproduce la bitácora y clasifica fallos de integridad, cobertura o importe. |
| Salida | Liberar únicamente con padrón completo, conciliación aprobada y visto bueno de Operaciones. Conservar el lote previo para reversión. |

## Seguimiento de la mejora

La necesidad de información es decidir si se puede confiar en el cierre diario. Para medir cobertura se dividen las tiendas activas con declaración recibida entre las tiendas activas esperadas. Si el padrón está vacío, la medida queda sin definir y se suspende el pase. La meta del piloto es 100 %. Operaciones responde por faltantes en cada corte y la dirección revisa reincidencias cada viernes.

Esta ficha aplica el proceso de medición de [ISO/IEC/IEEE 15939:2017](https://www.iso.org/standard/71197.html). En el ejercicio de CMMI Development 3.0, la revisión de las dos versiones documenta la corrección y deja una prueba de regresión para el siguiente cambio. La brecha de gobierno era que nadie contrastaba la cobertura con un padrón independiente. El seguimiento se inspira en [COBIT 2019, MEA01](https://www.isaca.org/resources/news-and-trends/industry-news/2019/governing-digital-transformation-using-cobit-2019). El ejercicio no acredita una certificación ni una evaluación de madurez.
