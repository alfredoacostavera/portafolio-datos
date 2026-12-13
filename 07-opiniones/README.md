# ¿Un clasificador de reseñas entiende un negocio nuevo?

Un equipo de atención quiere reservar la primera hora del día para revisar comentarios negativos. Si marcara todo como negativo, encontraría todas las quejas, pero tendría que leer la bandeja completa. La pregunta es cuánto se pierde al filtrar.

En la prueba de restaurantes (Yelp), el filtro mandó a revisión **545 de 992 frases**. Detectó 403 opiniones negativas y dejó pasar 91. Entre las 545 alertas, 142 eran positivas. Usaría esta clasificación para ordenar la bandeja y conservaría una revisión por muestreo de las frases descartadas.

| Origen reservado para prueba | F1 de la clase negativa | F1 si se marca todo | Falsas alertas |
|---|---:|---:|---:|
| Amazon | 0.777 | 0.670 | 110 |
| IMDb | 0.745 | 0.667 | 217 |
| Yelp | 0.776 | 0.665 | 142 |

El principal problema apareció en cine. De las 496 frases positivas de IMDb, 217 activaron una alerta. Antes de extender el filtro a ese sector pediría una muestra etiquetada del nuevo dominio.

## Diseño de la prueba

[El código](clasificar.py) normaliza mayúsculas y espacios y excluye todas las apariciones de textos repetidos. Quedan 2,960 frases de las 3,000 originales. En cada vuelta se entrenan TF-IDF y regresión logística con dos fuentes y se reserva la tercera completa. F1 combina precisión y sensibilidad. Las frases están en inglés y la muestra original está balanceada, por lo que el desempeño en una bandeja en español requiere otra evaluación.

Ejecuta `python clasificar.py` para generar [las matrices de confusión](evaluacion.csv). Datos de [D. Kotzias, Sentiment Labelled Sentences, UCI](https://archive.ics.uci.edu/dataset/331/sentiment+labelled+sentences), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
