# Revisar una quinta parte de los registros puede abarcar casi dos tercios del código

Con una complejidad ciclomática mínima de cuatro, la lista de revisión incluye **440 de 2,109 registros** de KC1. Ahí aparecen 169 de los 326 registros con defecto. Parece un buen recorte, hasta que se suma el tamaño de esos módulos. Representan el **64.0 %** del volumen medido en líneas de código.

Para planear la próxima revisión pediría una muestra de horas por módulo y compararía defectos encontrados por hora. Usar el número de registros como presupuesto deja fuera esa diferencia de tamaño.

[Cuaderno ejecutado](analisis.ipynb) · [Sensibilidad a 15 umbrales](umbrales.csv)

## Dos preguntas distintas

**¿Qué perfiles se parecen?** K-Means separó dos grupos con medianas de 30 y 4 líneas y tasas observadas de defecto de 29.8 % y 6.0 %. El grupo se definió sin usar la etiqueta. Las dos componentes principales que se muestran explican el 83.6 % de la varianza transformada.

![Proyección de los perfiles de código](perfiles.png)

**¿Qué registros conviene revisar primero?** En cinco particiones agrupadas por perfil, la precisión promedio (AP) de la regresión logística fue 0.431. Ordenar únicamente por complejidad dio 0.332. La prevalencia fue 0.155. Es una comparación interna en un solo sistema.

Encontré 897 repeticiones exactas. Al conservar una fila por combinación completa, el mismo umbral abarca el 35.2 % de las filas y el 70.4 % del código. Sin un identificador de módulo, borrar esas repeticiones podría eliminar funciones distintas. Por eso se muestran los dos cálculos.

Abre el cuaderno en Jupyter con Python 3.12 y ejecuta todas las celdas desde esta carpeta. Se verifica la huella SHA-256 de [KC1, versión 1 de OpenML](https://www.openml.org/d/1067). Datos de NASA Metrics Data Program, distribuidos por el repositorio PROMISE de Sayyad Shirabad y Menzies (2005).
