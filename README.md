# Alfredo Acosta Vera

Ingeniero informático y estudiante de la Maestría en Ingeniería de Software. Me interesa cómo cambian las decisiones de una empresa cuando se mide bien el trabajo. Aquí reúno análisis de ventas, logística y calidad de software, junto con ejercicios de planeación y control.

**[Explorar el portafolio interactivo](https://alfredoacostavera.github.io/)** · [Ver los casos de gestión](https://alfredoacostavera.github.io/#gestion) · [Consultar las competencias por archivo](COMPETENCIAS.md)

## Tres decisiones para empezar

| Pregunta | Resultado | Evidencia |
|---|---|---|
| ¿Qué categoría conviene revisar aunque la cadena venda más? | Electrónica perdió $210,260 USD de utilidad bruta. | [Ventas con Power BI y Excel](01-ventas/) |
| ¿Vale la pena gastar $3,000 MXN en adelantar el tablero? | La integración seguiría bloqueando la entrega. | [Ruta crítica y valor ganado](04-implantacion/) |
| ¿Alcanza con revisar el 21 % de los registros? | El corte incluye el 52 % de los registros con defecto y abarca el 64 % del código. | [Análisis reproducible de KC1](03-calidad/) |

## Análisis de datos

1. [Rentabilidad en 50 jugueterías](01-ventas/) — dos páginas de Power BI, 17 medidas DAX y un presupuesto editable en Excel. Caso de una cadena ficticia.
2. [Retrasos y satisfacción en Olist](02-entregas/) — consultas SQL que conservan una fila por pedido, incluso cuando hay varias encuestas.
3. [Prioridad de revisión de software](03-calidad/) — métricas de KC1, reducción de dimensionalidad, agrupamiento y validación por perfiles.
4. [Pronóstico de demanda de bicicletas](06-demanda/) — prueba temporal de 92 días con una comparación contra la semana anterior.
5. [Clasificación de reseñas en inglés](07-opiniones/) — evaluación en tres sectores distintos al de entrenamiento.

## Gestión de proyectos

- [Recuperar un cronograma](04-implantacion/). Una simulación de costos, dependencias y alternativas para el patrocinador.
- [Estimar capacidad de entrega](05-flujo/). Dieciséis semanas de incidencias públicas de pandas y una prueba retrospectiva del pronóstico.
- [Elegir iniciativas con recursos limitados](08-cartera/). Una cartera ficticia con ocho proyectos, dependencias y dos restricciones.
- [Aceptar o detener una liberación](09-liberacion/). Requisitos, revisión de código y pruebas ejecutables sobre un lote simulado.

## Reproducir los resultados

Los informes, las gráficas y las salidas agregadas se pueden consultar sin instalar software. Cada carpeta incluye su fuente, el alcance y el comando para repetir el cálculo. El primer caso incluye el [proyecto editable de Power BI](01-ventas/Ventas-Power-BI.zip), su [guía de apertura](01-ventas/POWER-BI.md) y el [tablero web](https://alfredoacostavera.github.io/#01-ventas).

Para ejecutar el código, utiliza Python 3.12. Desde la raíz, en PowerShell, crea un entorno e instala las bibliotecas.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe 04-implantacion/control.py
.\.venv\Scripts\python.exe 05-flujo/flujo.py
.\.venv\Scripts\python.exe 08-cartera/cartera.py
.\.venv\Scripts\python.exe 09-liberacion/aceptacion.py
```

Los cuatro ejercicios de gestión funcionan con la biblioteca estándar. Los otros casos descargan datos de sus fuentes cuando faltan los archivos locales. El cuaderno se puede abrir en Jupyter o en VS Code con la extensión Jupyter. Para volver a dibujar la gráfica de demanda ejecuta `python 06-demanda/grafica.py` después del pronóstico.

Los casos son ejercicios de portafolio. Las cifras de ahorro, gasto y capacidad futura pertenecen a sus respectivos escenarios. Las fuentes y los términos de reutilización de los datos se indican en cada estudio.
