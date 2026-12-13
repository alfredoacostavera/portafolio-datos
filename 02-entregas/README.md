# Por dónde empezar a revisar los retrasos de Olist

São Paulo tuvo 1,820 entregas tardías y Río de Janeiro 1,495. Si la prioridad es reducir el número de clientes que además dejaron una mala calificación, el orden cambia. **Río sumó 1,064 casos frente a 971 en São Paulo**, pese a tener menos de un tercio de sus pedidos entregados.

Probaría en Río un aviso preventivo a clientes cuyos pedidos sigan en tránsito al terminar el día prometido. Para saber si funciona, asignaría el aviso al azar entre pedidos elegibles y mediría tanto la respuesta a la encuesta como la proporción de notas de una o dos estrellas. Una asociación histórica por sí sola no permite calcular el efecto del aviso.

| Entrega respecto a la promesa | Pedidos calificados | Con una o dos estrellas |
|---|---:|---:|
| A tiempo | 89,443 | 9.27 % |
| 1 a 3 días después | 1,852 | 32.13 % |
| 4 a 7 días después | 1,748 | 67.68 % |
| Más de 7 días después | 2,781 | 79.29 % |

## La unidad de análisis es el pedido

De 99,441 pedidos se conservaron 96,470 entregados con fechas válidas. Un pedido puede tener varias encuestas. [El modelo](modelo.sql) selecciona la última respuesta con una función de ventana y resuelve empates por orden del archivo. La unión izquierda conserva pedidos sin calificación para calcular la puntualidad. El indicador de satisfacción solo incluye respuestas.

[Consultas en SQLite](analisis.sql) · [Detalle por plazo](plazos.csv) · [Estados con 500 entregas o más](estados.csv)

Ejecuta `python ejecutar.py` en esta carpeta. El programa descarga el ZIP y genera dos tablas agregadas en CSV. Si Kaggle exige inicio de sesión, descarga el archivo original y guárdalo como `olist.zip`. Fuente y atribución de los resultados derivados [Olist, Brazilian E-Commerce Public Dataset, 2016–2018](https://www.kaggle.com/olistbr/brazilian-ecommerce), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Se excluyen identificadores y texto de clientes de los resultados compartidos.
