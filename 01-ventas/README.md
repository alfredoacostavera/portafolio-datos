# Las ventas crecieron 30.9 %. ¿Qué pasó con el margen?

En las 50 tiendas de Maven Toys, la utilidad bruta aumentó $252,205 USD de enero a septiembre de 2023 frente al mismo periodo de 2022. Por cada 100 dólares vendidos quedaron $26.20 después del costo de mercancía, frente a $29.55 el año anterior.

[Explorar el tablero web](https://alfredoacostavera.github.io/#01-ventas) · [Descargar el proyecto de Power BI](Ventas-Power-BI.zip) · [Descargar el libro de Excel](ventas.xlsx)

El [informe de Power BI](POWER-BI.md) permite comparar ventas y presupuesto, y después revisar qué categorías explican el cambio de utilidad. Cuenta con filtros de mes y categoría. En la web también se puede cambiar la meta de crecimiento.

![Comparación de ventas y presupuesto](margen.png)

**Revisaría primero Electrónica.** Conservó el mayor margen de 2023 (40.6 %), pero vendió 24,133 unidades menos y perdió $210,260 de utilidad bruta. En cambio, Arte y manualidades aportó $335,745 adicionales de utilidad. Antes de recortar el espacio de Electrónica, comprobaría si faltó inventario o si cambió la demanda por producto. Una foto del inventario al cierre no alcanza para distinguirlo.

## Cómo probar una meta diferente

En la pestaña Margen, cambia C5 para comparar cada categoría contra el mismo periodo del año anterior. El crecimiento de 15 % es un supuesto del ejercicio. Con esa meta, la cadena superó el presupuesto por $843,941. Al 30 %, la diferencia baja a $45,924. C16 busca el margen de una categoría. Cruce contiene la tabla dinámica y Datos permite filtrar los 90 agregados mensuales.

[El script](preparar.py) valida los identificadores, cruza 829,262 transacciones con el catálogo y calcula en centavos. Ejecuta `python preparar.py` y compara [el resultado](mensual.csv) con Datos. Se tomaron los precios y costos de catálogo como constantes. La utilidad excluye gastos de operación.

Fuente de datos ficticios en dominio público [Maven Analytics, Mexico Toy Sales](https://mavenanalytics.io/data-playground/mexico-toy-sales). El diccionario del ZIP especifica USD. El archivo utilizado cubre enero de 2022 a septiembre de 2023.
